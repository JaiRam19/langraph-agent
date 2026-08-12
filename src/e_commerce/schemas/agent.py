from typing import Optional

from pydantic import BaseModel


class AgentChatRequest(BaseModel):
    prompt: str
    thread_id: Optional[str] = None # None = new conversation; provided = resuming a paused one


class AgentChatResponse(BaseModel):
    response: str
    thread_id: str  # client must send this back if we're waiting on a follow-up
    awaiting_input: bool # True if the graph is paused, waiting for the user's next reply

