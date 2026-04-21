from sqlalchemy import Column, Integer, String, DateTime, BigInteger
from datetime import datetime
from app.models.base import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, autoincrement=True) # Внутренний ID базы
    user_id = Column(BigInteger, unique=True, nullable=False) # ID из Телеграма (BigInteger!)
    user_nickname = Column(String) # Юзернейм
    timestamp = Column(DateTime, default=datetime.utcnow) # Время регистрации

