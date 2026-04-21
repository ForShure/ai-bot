import logging

from aiogram import Router
from aiogram.types import Message
from core.database import session_maker
from app.services.sql_requests import get_or_create_user, save_message, get_dialog_history
from integrations.ai.openai_client import get_ai_answer


chat_router = Router()

@chat_router.message()
async def process_text(message: Message):
    async with session_maker() as session:
        await get_or_create_user(
            session,
            message.from_user.id,
            message.from_user.first_name,
        )
        await save_message(session,message.from_user.id, role='user', content=message.text)
        history = await get_dialog_history(session, message.from_user.id)
        logging.info(f"TEXT_USER: '{message.text}'")

        system_prompt = [
            {"role": "system",
             "content": "You are a helpful assistant for a barber shop. Help users choose hairstyles and book services."}
        ]
        context_for_ai = system_prompt + history

        try:
            posl = await get_ai_answer(context_for_ai)
            await save_message(session, message.from_user.id, role='assistant', content=posl)
        except Exception as e:
            # 2. Выведем саму причину ошибки от OpenAI
            print(f"!!! ОШИБКА OPENAI: {e} !!!")
            posl = "SERVER ERROR"

        await message.answer(posl)




