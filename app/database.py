from motor.motor_asyncio import AsyncIOMotorClient

MONGODB_URL = "mongodb://localhost:27017"
client = AsyncIOMotorClient(MONGODB_URL)
db = client.interaction_db

chat_logs = db.chat_logs
questions = db.questions
support_tickets = db.support_tickets
notifications = db.notifications