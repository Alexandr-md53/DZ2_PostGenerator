# -*- coding: utf-8 -*-
import os
from openai import OpenAI
from dotenv import load_dotenv

# Загружаем переменные из .env
load_dotenv()

# Инициализация клиента OpenRouter
client = OpenAI(
    api_key=os.getenv("OPENROUTER_KEY"),
    base_url="https://openrouter.ai/api/v1"
)

def improve_text(text: str) -> str:
    try:
        # Расширенный промпт для улучшения поста
        prompt = f"""
Ты опытный маркетолог садового центра.

Преобразуй описание растения в привлекательный пост для социальных сетей.

Требования:
- живой и дружелюбный стиль;
- подчеркни преимущества растения;
- добавь эмоциональность;
- добавь призыв к действию;
- не выдумывай факты.

Исходный текст:

{text}
"""

        # Отладочная печать
        print("MODEL:", "nex-agi/nex-n2-pro:free")
        print("TEXT:", text[:100])

        # Запрос к модели Nex AGI
        response = client.chat.completions.create(
            model="nex-agi/nex-n2-pro:free",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.7
        )
        print("FULL RESPONSE:", response)

        result = response.choices[0].message.content
        print("RESULT:", result)
        return result
    except Exception as e:
        print("ERROR:", repr(e))
        raise

# Проверка загрузки ключа и окружения
print("OPENROUTER_KEY:", os.getenv("OPENROUTER_KEY"))
print("CURRENT DIR:", os.getcwd())
print("ENV FILE EXISTS:", os.path.exists(".env"))
