from database import db
from utils.razorpay_utils import get_razorpay_client

async def create_new_order(user_id: str, plan_id: str):
    connection = db.get_connection()
    if not connection:
        return {"success": False, "message": "Database connection failed"}
    
    try:
        cursor = connection.cursor(dictionary=True)
        
        # Get plan details
        plan_query = "SELECT plan_amount FROM plans WHERE plan_id = %s"
        cursor.execute(plan_query, (plan_id,))
        plan = cursor.fetchone()
        
        if not plan:
            return {"success": False, "message": "Plan not found"}
        
         #Load Razorpay client from DB
        razorpay_client, razorpay_key_id = get_razorpay_client()
        # Create Razorpay order
        CGST_PERCENT = 9
        SGST_PERCENT = 9

        base_amount = plan["plan_amount"]

        cgst = base_amount * CGST_PERCENT / 100
        sgst = base_amount * SGST_PERCENT / 100
        total_amount = base_amount + cgst + sgst
        razorpay_order = razorpay_client.create_order(total_amount)
        
        # Insert order into database
        order_query = """
        INSERT INTO orders (user_id, plan_id, razorpay_order_id, amount, currency, status) 
        VALUES (%s, %s, %s, %s, %s, %s)
        """
        cursor.execute(order_query, (
            user_id,
            plan_id,
            razorpay_order['id'],
            total_amount,
            razorpay_order['currency'],
            'CREATED'
        ))
        connection.commit()
        
        return {
            "success": True,
            "order_id": razorpay_order["id"],
            "key_id": razorpay_key_id,
            "amount": total_amount,
            "currency": razorpay_order["currency"]
        }
    
    except Exception as e:
        return {"success": False, "message": str(e)}
    finally:
        cursor.close()
        connection.close()