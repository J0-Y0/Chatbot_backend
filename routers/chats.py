from fastapi import APIRouter
from starlette import status

from database import db_dependency
from models import Chat

router = APIRouter(prefix="/chats", tags=["chats"])


@router.get("/")
async def get_all_chats(db:db_dependency):
    return db.query(Chat).all()
@router.post("",status_code=status.HTTP_201_CREATED)
async def create_chat(chat:ChatRequest):


