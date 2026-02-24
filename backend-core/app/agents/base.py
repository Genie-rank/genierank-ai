import asyncio
import json
from abc import ABC, abstractmethod
from app.core.event_bus import event_bus
from app.models.task_message import AgentTaskMessage

class BaseAgent(ABC):
    def __init__(self, name: str, channels: list[str]):
        self.name = name
        self.channels = channels
        self._is_running = False

    async def start(self):
        """Starts the agent listening on its assigned channels."""
        self._is_running = True
        print(f"[{self.name}] Agent started. Listening on {self.channels}")
        
        # Subscribe to all assigned channels
        for channel in self.channels:
            pubsub = await event_bus.subscribe(channel)
            asyncio.create_task(self._listen(pubsub, channel))

    async def _listen(self, pubsub, channel: str):
        """Background listener loop for a specific channel."""
        while self._is_running:
            try:
                message = await pubsub.get_message(ignore_subscribe_messages=True, timeout=1.0)
                if message:
                    task_data = json.loads(message['data'])
                    task = AgentTaskMessage(**task_data)
                    print(f"[{self.name}] Received task {task.task_id} from {task.source_agent} on {channel}")
                    
                    # Process the task asynchronously
                    asyncio.create_task(self.process_task(task))
            except Exception as e:
                print(f"[{self.name}] Error in listener for {channel}: {e}")
                await asyncio.sleep(1)

    async def stop(self):
        """Stops the agent from listening."""
        self._is_running = False
        print(f"[{self.name}] Agent stopped.")

    @abstractmethod
    async def process_task(self, task: AgentTaskMessage):
        """Logic to process an incoming task. Must be implemented by subclasses."""
        pass
    
    async def publish_task(self, channel: str, task: AgentTaskMessage):
        """Helper to send a task to another agent."""
        await event_bus.publish(channel, task)
