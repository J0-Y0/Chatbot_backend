from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from typing import List, Optional

from database import Base


class ChatSession(Base):
    __tablename__ = 'sessions'

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    created_at: Mapped[str] = mapped_column(String, nullable=True)

    # Bidirectional Relationship to chats (one-to-many)
    chats: Mapped[List["Chat"]] = relationship(back_populates="session", cascade="all, delete-orphan")


class Chat(Base):
    __tablename__ = 'chats'

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    user_prompt: Mapped[str] = mapped_column(String)
    ai_response: Mapped[str] = mapped_column(String)
    session_id: Mapped[int] = mapped_column(ForeignKey('sessions.id'))

    # Bidirectional Relationship to session (many-to-one)
    session: Mapped["ChatSession"] = relationship(back_populates="chats")