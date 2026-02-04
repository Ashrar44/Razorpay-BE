from fastapi import APIRouter, Request, Header
from core_functions.webhook_functions import handle_razorpay_webhook

router = APIRouter(prefix="/webhook", tags=["Webhook"])

@router.post("/razorpay")
async def razorpay_webhook(
    request: Request,
    x_razorpay_signature: str = Header(None)
):
    payload = await request.json()
    return await handle_razorpay_webhook(payload, x_razorpay_signature)