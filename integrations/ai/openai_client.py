from app.config.config import AI_MODEL
from openai import AsyncOpenAI
from app.config.config import OPENAI_API_KEY

client = AsyncOpenAI(api_key=OPENAI_API_KEY)

async def get_ai_answer(context: list) -> str:
    response = await client.chat.completions.create(
        model=AI_MODEL,
        messages=context,
        max_completion_tokens=300,
    )

    return response.choices[0].message.content