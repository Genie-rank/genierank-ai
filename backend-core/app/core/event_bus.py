import json
import redis.asyncio as redis
from app.models.task_message import AgentTaskMessage
import os

REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379/0")

class EventBus:
    def __init__(self):
        self.redis = redis.from_url(REDIS_URL, decode_responses=True)

    async def publish(self, channel: str, message: AgentTaskMessage):
        """
        Publish a structured task message to a specific agent channel.
        """
        await self.redis.publish(channel, json.dumps(message.model_dump()))

    async def subscribe(self, channel: str):
        """
        Subscribe to a specific agent channel to receive tasks.
        """
        pubsub = self.redis.pubsub()
        await pubsub.subscribe(channel)
        return pubsub

# Global instance
event_bus = EventBus()
