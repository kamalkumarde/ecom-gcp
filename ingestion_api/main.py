from fastapi import FastAPI
from ingestion_api.app.routers.orders import router as orders_router


app = FastAPI(
    title="Ecom Ingestion API",
    version="1.0.0",
    description="Handles order ingestion and pushes to Pub/Sub"
)

@app.get("/health")
def health_check():
    return {"status": "ok"}

app.include_router(orders_router)
