from groq import Groq
from langchain_core.messages import AIMessage
from langchain_core.runnables import Runnable
from config import GROQ_API_KEY

class GrokChatModel(Runnable):
    def __init__(self, model="llama-3.3-70b-versatile"):
        self.client = Groq(api_key=GROQ_API_KEY)
        self.model = model

    def _convert_message(self, m):
        if isinstance(m, dict):
            role = m.get("role") or m.get("type")
            content = m.get("content")
        else:
            role = m.type
            content = m.content

        if role == "human":
            role = "user"
        elif role == "ai":
            role = "assistant"
        
        return {"role": role, "content": content}

    def invoke(self, messages, **kwargs):
        completion = self.client.chat.completions.create(
            model=self.model,
            messages=[self._convert_message(m) for m in messages]
        )

        return AIMessage(content=completion.choices[0].message.content)
