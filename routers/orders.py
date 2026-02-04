from fastapi import APIRouter
from pydantic import BaseModel
from core_functions.orders_functions import create_new_order

router = APIRouter(prefix="/orders", tags=["Orders"])

class CreateOrderRequest(BaseModel):
    user_id: str
    plan_id: str

@router.post("/create")
async def create_order(data: CreateOrderRequest):
    return await create_new_order(data.user_id, data.plan_id)