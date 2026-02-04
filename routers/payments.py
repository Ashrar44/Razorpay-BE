from fastapi import APIRouter
from pydantic import BaseModel
from core_functions.payments_functions import verify_payment_process

router = APIRouter(prefix="/payments", tags=["Payments"])

# 🔹 (Optional) Verify – keep for future
class VerifyPaymentRequest(BaseModel):
    user_id: str
    razorpay_order_id: str
    razorpay_payment_id: str
    razorpay_signature: str

@router.post("/verify")
async def verify_payment(data: VerifyPaymentRequest):
    return await verify_payment_process(
        data.user_id,
        data.razorpay_order_id,
        data.razorpay_payment_id,
        data.razorpay_signature
    )
