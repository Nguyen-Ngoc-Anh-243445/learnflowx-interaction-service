from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from typing import Dict, List
import json, asyncio
from datetime import datetime

from app.database import chat_logs
from app.models import ChatMessage

router = APIRouter()

class ConnectionManager:
    def __init__(self):
        self.active_connections: Dict[str, List[WebSocket]] = {}

    async def connect(self, websocket: WebSocket, room_id: str):
        await websocket.accept()
        self.active_connections.setdefault(room_id, []).append(websocket)

    def disconnect(self, websocket: WebSocket, room_id: str):
        if room_id in self.active_connections:
            self.active_connections[room_id].remove(websocket)
            if not self.active_connections[room_id]:
                del self.active_connections[room_id]

    async def broadcast(self, message: str, room_id: str):
        for ws in self.active_connections.get(room_id, []):
            await ws.send_text(message)

manager = ConnectionManager()

@router.websocket("/ws/chat/{course_id}")
async def websocket_chat(ws: WebSocket, course_id: str):
    await manager.connect(ws, course_id)
    try:
        while True:
            data = await ws.receive_text()
            msg = ChatMessage(**json.loads(data))
            await chat_logs.insert_one(msg.dict())
            await manager.broadcast(data, course_id)
    except WebSocketDisconnect:
        manager.disconnect(ws, course_id)

@router.websocket("/ws/notifications/{user_id}")
async def websocket_notifications(ws: WebSocket, user_id: str):
    await manager.connect(ws, f"user_{user_id}")
    try:
        while True:
            await asyncio.sleep(1)
    except WebSocketDisconnect:
        manager.disconnect(ws, f"user_{user_id}")
