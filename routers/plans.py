from fastapi import APIRouter
from core_functions.plans_functions import get_all_plans

router = APIRouter(prefix="/plans", tags=["Plans"])

@router.get("/details")
async def get_plans():
    return await get_all_plans()
