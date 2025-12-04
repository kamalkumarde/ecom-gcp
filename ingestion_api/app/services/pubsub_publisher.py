from google.cloud import pubsub_v1
import json
from ingestion_api.app.config.settings import settings
from ingestion_api.app.utils.logger import get_logger

logger = get_logger(__name__)

class PubSubPublisher:
    def __init__(self, project_id: str):
        self.project_id = project_id
        self.publisher = pubsub_v1.PublisherClient()

    def publish_message(self, topic_id: str, message: dict) -> str:
        """
        Publishes a message to a Pub/Sub topic.
        """
        try:
            topic_path = self.publisher.topic_path(self.project_id, topic_id)

            data = json.dumps(message).encode("utf-8")

            future = self.publisher.publish(topic_path, data)
            message_id = future.result()

            logger.info(f"Published message to {topic_id}: {message_id}")
            return message_id

        except Exception as exc:
            logger.error(f"Pub/Sub publishing failed: {exc}")
            raise

# Global publisher instance
pubsub_publisher = PubSubPublisher(settings.PROJECT_ID)
