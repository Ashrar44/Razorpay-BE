import razorpay
import hmac
import hashlib
from database import db

class RazorpayClient:
    def __init__(self, key_id: str, key_secret: str):
        self.key_id = key_id
        self.key_secret = key_secret
        self.client = razorpay.Client(auth=(key_id, key_secret))
        
    def create_order(self, amount: float, currency: str = "INR"):
        order_data = {
            'amount': int(amount * 100),  # Convert to paise
            'currency': currency,
            'payment_capture': 1
        }
        return self.client.order.create(order_data)
    
    def verify_payment_signature(self, razorpay_order_id: str, razorpay_payment_id: str, razorpay_signature: str):
        generated_signature = hmac.new(
            self.key_secret.encode(),
            f"{razorpay_order_id}|{razorpay_payment_id}".encode(),
            hashlib.sha256
        ).hexdigest()
        return hmac.compare_digest(generated_signature, razorpay_signature)
    
def get_razorpay_client():
    """
    Load Razorpay keys from DB (ACTIVE key only)
    """
    connection = db.get_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("""
        SELECT key_id, key_secret
        FROM razorpay_key
        WHERE status = 1
        LIMIT 1
    """)

    row = cursor.fetchone()

    cursor.close()
    connection.close()

    if not row:
        raise Exception("Razorpay key not found in database")

    client = RazorpayClient(row["key_id"], row["key_secret"])
    return client, row["key_id"]