from pydantic import BaseModel, Field
from typing import List, Optional, Dict
from datetime import datetime
from bson import ObjectId

class PyObjectId(ObjectId):
    @classmethod
    def __get_validators__(cls):
        yield cls.validate

    @classmethod
    def validate(cls, v):
        if not ObjectId.is_valid(v):
            raise ValueError("Invalid ObjectId")
        return ObjectId(v)

class ChatMessage(BaseModel):
    user_id: str
    username: str
    course_id: str
    lesson_id: Optional[str] = None
    message: str
    timestamp: datetime = Field(default_factory=datetime.utcnow)

class QuestionCreate(BaseModel):
    user_id: str
    username: str
    lesson_id: str
    course_id: str
    question: str
    code_snippet: Optional[str] = None

class AnswerCreate(BaseModel):
    user_id: str
    username: str
    answer: str
    is_ta: bool = False

class SupportTicketCreate(BaseModel):
    user_id: str
    username: str
    email: str
    subject: str
    description: str
    priority: str = "medium"
    category: str

class SupportTicketUpdate(BaseModel):
    status: Optional[str] = None
    assigned_to: Optional[str] = None
    response: Optional[str] = None

class NotificationCreate(BaseModel):
    user_id: str
    title: str
    message: str
    type: str
    link: Optional[str] = None
