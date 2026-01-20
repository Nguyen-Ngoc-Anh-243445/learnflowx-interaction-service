from fastapi import APIRouter
from datetime import datetime
import json

from app.database import notifications
from app.models import NotificationCreate
from app.websocket import manager

router = APIRouter(prefix="/api/notifications", tags=["Notifications"])

@router.post("")
async def create_notification(n: NotificationCreate):
    data = n.dict()
    data["is_read"] = False
    data["created_at"] = datetime.utcnow()

    result = await notifications.insert_one(data)
    data["_id"] = str(result.inserted_id)

    await manager.broadcast(
        json.dumps(data, default=str),
        f"user_{n.user_id}"
    )
    return data

async def send_notification(user_id: str, title: str, message: str):
    await create_notification(NotificationCreate(
        user_id=user_id,
        title=title,
        message=message,
        type="info"
    ))

async def send_notification_to_tas(title: str, message: str, course_id: str):
    pass

async def send_notification_to_support_team(title: str, message: str, priority: str):
    pass
