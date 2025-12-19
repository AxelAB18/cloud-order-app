from fastapi import FastAPI
from app.routes.order_routes import router as order_router

app = FastAPI(title="Orders Service")

app.include_router(order_router)
