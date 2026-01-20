from fastapi import APIRouter, HTTPException
from datetime import datetime
from bson import ObjectId

from app.database import support_tickets
from app.models import SupportTicketCreate, SupportTicketUpdate
from app.notifications import send_notification, send_notification_to_support_team

router = APIRouter(prefix="/api/support/tickets", tags=["Tickets"])

@router.post("")
async def create_ticket(t: SupportTicketCreate):
    data = t.dict()
    data.update({
        "status": "open",
        "assigned_to": None,
        "responses": [],
        "created_at": datetime.utcnow(),
        "updated_at": datetime.utcnow()
    })
    result = await support_tickets.insert_one(data)
    data["_id"] = str(result.inserted_id)

    await send_notification_to_support_team(
        f"Ticket mới: {t.subject}",
        t.description,
        t.priority
    )
    return data

@router.patch("/{ticket_id}")
async def update_ticket(ticket_id: str, u: SupportTicketUpdate):
    update = {k: v for k, v in u.dict().items() if v is not None}
    update["updated_at"] = datetime.utcnow()

    result = await support_tickets.update_one(
        {"_id": ObjectId(ticket_id)},
        {"$set": update}
    )
    if result.modified_count == 0:
        raise HTTPException(404, "Ticket not found")

    ticket = await support_tickets.find_one({"_id": ObjectId(ticket_id)})
    if ticket:
        await send_notification(
            ticket["user_id"],
            "Ticket được cập nhật",
            "Ticket của bạn vừa được cập nhật"
        )
    return {"message": "Ticket updated"}
