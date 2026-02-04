from database import db
from utils.razorpay_utils import get_razorpay_client


async def verify_payment_process(user_id: str, razorpay_order_id: str, razorpay_payment_id: str, razorpay_signature: str):
    connection = db.get_connection()
    if not connection:
        return {"success": False, "message": "Database connection failed"}
    cursor=None

    try:

        razorpay_client, _ = get_razorpay_client()
        # Verify signature
        is_valid = razorpay_client.verify_payment_signature(
            razorpay_order_id,
            razorpay_payment_id,
            razorpay_signature
        )
        
        if not is_valid:
            return {"success": False, "message": "Invalid payment signature"}
        
        cursor = connection.cursor(dictionary=True)
        
        # Get order details
        order_query = "SELECT amount, status FROM orders WHERE razorpay_order_id = %s"
        cursor.execute(order_query, (razorpay_order_id,))
        order = cursor.fetchone()
        
        if not order:
            return {"success": False, "message": "Order not found"}
        if order["status"] == "PAID":
            return {"success": True, "message": "Payment already verified"}

        # Insert payment record
        payment_query = """
        INSERT INTO payments (user_id, razorpay_payment_id, razorpay_order_id, amount, status) 
        VALUES (%s, %s, %s, %s, %s)
        """
        cursor.execute(payment_query, (
            user_id,
            razorpay_payment_id,
            razorpay_order_id,
            order['amount'],
            'PAID'
        ))
        
        # Update order status
        update_order_query = "UPDATE orders SET status = %s WHERE razorpay_order_id = %s"
        cursor.execute(update_order_query, ('PAID', razorpay_order_id))
        
        connection.commit()
        
        return {"success": True, "message": "Payment verified successfully"}
    except Exception as e:
        connection.rollback()
        return {"success": False, "message": str(e)}
    finally:
        if cursor:
         cursor.close()
        connection.close()