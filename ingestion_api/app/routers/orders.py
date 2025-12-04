from fastapi import APIRouter, HTTPException
from ingestion_api.app.models.order import Order
from ingestion_api.app.services.pubsub_publisher import pubsub_publisher
from ingestion_api.app.config.settings import settings

router = APIRouter(prefix="/orders", tags=["orders"])

@router.post("/ingest")
async def ingest_order(order: Order):
    try:
        message_id = pubsub_publisher.publish_message(
            topic_id=settings.ORDERS_TOPIC,
            message=order.model_dump()
        )
        return {"status": "success", "message_id": message_id}

    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))
