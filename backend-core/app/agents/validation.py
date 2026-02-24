from app.agents.base import BaseAgent
from app.models.task_message import AgentTaskMessage

class ValidationAgent(BaseAgent):
    """
    Responsibilities:
    Simulates changes before Execution
    Checks for duplicate H1, keyword stuffing, broken schema
    Approves or rejects execution task
    """
    def __init__(self):
        super().__init__(name="ValidationAgent", channels=["validation_agent"])

    async def process_task(self, task: AgentTaskMessage):
        print(f"[{self.name}] Running safety validation for {task.site_id}")
        
        # Placeholder for logic
        # If safe, send execution_approved back to orchestrator
        pass

validation_agent = ValidationAgent()
