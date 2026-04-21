from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, BigInteger
from datetime import datetime
from app.models.base import Base

class Message(Base):
    __tablename__ = "messages"

    id = Column(Integer, primary_key=True, autoincrement=True)

    user_id = Column(BigInteger, ForeignKey("users.user_id"), nullable=False)
    role = Column(String)      # 'user' или 'assistant'
    content = Column(Text)     # Сам текст сообщения
    timestamp = Column(DateTime, default=datetime.utcnow) # Время