from fastapi import FastAPI
import uvicorn
from routers import auth, plans, orders, payments, webhook
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="Razorpay Subscription API",
    description="FastAPI backend for Razorpay subscription system",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # dev only
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Routers
app.include_router(auth.router)
app.include_router(plans.router)
app.include_router(orders.router)
app.include_router(payments.router)
app.include_router(webhook.router)

@app.get("/")
def home():
    return {"message": "Razorpay Subscription API"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8080)