from pydantic import BaseModel

class ChatRequest(BaseModel):
    message: str


class CreateMessage(ChatRequest):
    pass