from pydantic import BaseModel, Field
from typing import Optional, Dict, Any
import uuid

class AgentTaskMessage(BaseModel):
    task_id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    site_id: str
    issue_type: str
    priority: int = Field(default=0, description="Higher number = higher priority")
    recommended_action: Optional[str] = None
    execution_method: Optional[str] = None
    rollback_id: Optional[str] = None
    payload: Optional[Dict[str, Any]] = None
    source_agent: str
    target_agent: Optional[str] = None
    status: str = "pending" # pending, in_progress, completed, failed
