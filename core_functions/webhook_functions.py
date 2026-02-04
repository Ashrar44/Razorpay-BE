from database import db
import json
import os
import hmac
import hashlib

WEBHOOK_SECRET = os.getenv("RAZORPAY_WEBHOOK_SECRET")

async def handle_razorpay_webhook(payload: dict, signature: str):
    # 🔐 VERIFY SIGNATURE
    body = json.dumps(payload, separators=(',', ':'))

    expected_signature = hmac.new(
        WEBHOOK_SECRET.encode(),
        body.encode(),
        hashlib.sha256
    ).hexdigest()

    if not hmac.compare_digest(expected_signature, signature):
        return {"success": False, "message": "Invalid webhook signature"}

    connection = db.get_connection()
    if not connection:
        return {"success": False, "message": "Database connection failed"}

    try:
        cursor = connection.cursor()

        event_type = payload.get("event")
        event_id = payload.get("id")

        # Store webhook event
        cursor.execute("""
            INSERT INTO webhook_events (event_id, event_type, payload)
            VALUES (%s, %s, %s)
        """, (event_id, event_type, json.dumps(payload)))

        payment = payload.get("payload", {}).get("payment", {}).get("entity", {})
        razorpay_order_id = payment.get("order_id")
        razorpay_payment_id = payment.get("id")

        if razorpay_order_id:
            if event_type == "payment.captured":
                cursor.execute("""
                    UPDATE orders SET status='PAID'
                    WHERE razorpay_order_id=%s
                """, (razorpay_order_id,))

                # 🔥 INSERT payment row
                cursor.execute("""
                    INSERT INTO payments
                    (user_id, razorpay_payment_id, razorpay_order_id, amount, status)
                    SELECT user_id, %s, razorpay_order_id, amount, 'PAID'
                    FROM orders WHERE razorpay_order_id=%s
                """, (razorpay_payment_id, razorpay_order_id))

            elif event_type == "payment.failed":
                cursor.execute("""
                    UPDATE orders SET status='FAILED'
                    WHERE razorpay_order_id=%s
                """, (razorpay_order_id,))

        connection.commit()
        return {"success": True}

    except Exception as e:
        return {"success": False, "message": str(e)}

    finally:
        cursor.close()
        connection.close()
