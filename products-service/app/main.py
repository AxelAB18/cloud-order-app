from fastapi import FastAPI
from app.routes.product_routes import router as product_router

app = FastAPI(title="Products Service")

app.include_router(product_router)

@app.get("/")
def health():
    return {"status": "Products Service running"}
