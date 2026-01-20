from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.qa import router as qa_router
from app.tickets import router as ticket_router
from app.notifications import router as notif_router
from app.websocket import router as ws_router


app = FastAPI(title="Interaction Service")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(qa_router)
app.include_router(ticket_router)
app.include_router(notif_router)
app.include_router(ws_router)

@app.get("/health")
async def health_check():
    return {"status": "healthy"}
