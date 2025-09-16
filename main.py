from fastapi import FastAPI

from database import Base, engine
from routers import chats
app = FastAPI(
    title="Chatbot API",
    description="A simple chatbot API with sessions and chats",
    version="1.0.0",
)
Base.metadata.create_all(bind=engine)
app.include_router(chats.router)
@app.get("/")
def read_root():
    return {"message": "Welcome to Chatbot API"}