from fastapi import FastAPI
from pydantic import BaseModel
from graph import chat_app
from langchain_core.messages import HumanMessage

app = FastAPI()

class ChatRequest(BaseModel):
    thread_id: str
    message: str
    approved: bool | None = None

@app.post("/chat")
def chat(req: ChatRequest):
    input_state = {
        "messages": [HumanMessage(content=req.message)],
        "approved": req.approved
    }

    result = chat_app.invoke(
        input_state,
        config={"configurable": {"thread_id": req.thread_id}}
    )

    return {
        "reply": result["messages"][-1].content,
        "awaiting_approval": result.get("approved") is None
    }
