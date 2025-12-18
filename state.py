from typing import TypedDict, List, Optional
from langchain_core.messages import BaseMessage

class ChatState(TypedDict):
    messages: List[BaseMessage]
    pending_tool: Optional[dict]
    route: Optional[str]
