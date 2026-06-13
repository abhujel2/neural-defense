from pydantic import BaseModel
from typing import Optional, List, Dict, Any

class CommandRequest(BaseModel):
    command: str
    args: Optional[List[str]] = []

class CommandResponse(BaseModel):
    success: bool
    message: str
    log_entries: List[str]
    state_update: Dict[str, Any]
    xp_gained: int = 0
