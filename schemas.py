from pydantic import BaseModel, Field

class EmailRequest(BaseModel):
    recipient: str
    subject: str
    purpose: str 
    tone: str 