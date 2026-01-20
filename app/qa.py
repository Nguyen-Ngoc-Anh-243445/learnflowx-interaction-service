from fastapi import APIRouter, HTTPException, status
from datetime import datetime
from bson import ObjectId

from app.database import questions
from app.models import QuestionCreate, AnswerCreate
from app.notifications import send_notification, send_notification_to_tas

router = APIRouter(prefix="/api/questions", tags=["Q&A"])

@router.post("", status_code=status.HTTP_201_CREATED)
async def create_question(q: QuestionCreate):
    data = q.dict()
    data.update({
        "answers": [],
        "is_resolved": False,
        "created_at": datetime.utcnow(),
        "updated_at": datetime.utcnow()
    })
    result = await questions.insert_one(data)
    data["_id"] = str(result.inserted_id)

    await send_notification_to_tas(
        f"Câu hỏi mới từ {q.username}",
        q.question,
        q.course_id
    )
    return data

@router.post("/{question_id}/answer")
async def add_answer(question_id: str, a: AnswerCreate):
    answer = a.dict()
    answer["created_at"] = datetime.utcnow()

    result = await questions.update_one(
        {"_id": ObjectId(question_id)},
        {"$push": {"answers": answer}, "$set": {"updated_at": datetime.utcnow()}}
    )
    if result.modified_count == 0:
        raise HTTPException(404, "Question not found")

    q = await questions.find_one({"_id": ObjectId(question_id)})
    if q:
        await send_notification(
            q["user_id"],
            "Có câu trả lời mới",
            f"{a.username} đã trả lời câu hỏi của bạn"
        )

    return {"message": "Answer added"}
