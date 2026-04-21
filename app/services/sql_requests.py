from sqlalchemy import select, desc
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.user import User
from app.models.message import Message

async def get_or_create_user(session, user_id, user_nickname):
    result = await session.execute(
        select(User)
        .where(User.user_id == user_id)
    )
    user = result.scalar_one_or_none()
    if not user:
        user = User(user_id=user_id, user_nickname=user_nickname)
        session.add(user)
        await session.commit()
    return user
async def save_message(session, user_id, role, content):
    message = Message(
        user_id=user_id,
        role=role,
        content=content
    )
    session.add(message)
    await session.commit()

    return message


async def get_dialog_history(session, user_id):
    result = await session.execute(
        select(Message)
        .where(Message.user_id == user_id)
        .order_by(desc(Message.id))
        .limit(10)
    )

    messages = result.scalars().all()
    messages = list(messages)[::-1]

    return [
        {"role": msg.role, "content": msg.content}
        for msg in messages
    ]