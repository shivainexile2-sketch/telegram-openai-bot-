import openai
import os
from aiogram import Bot, Dispatcher, types
from aiogram.utils import executor

from fastapi import FastAPI
import uvicorn
import threading

# Создаём веб-приложение (для Render)
app = FastAPI()

@app.get("/")
def home():
    return {"status": "bot is running"}

# Загрузка ключей
openai.api_key = os.getenv("OPENAI_API_KEY")
TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")

bot = Bot(token=TELEGRAM_TOKEN)
dp = Dispatcher(bot)

@dp.message_handler()
async def handle_message(message: types.Message):
    response = openai.ChatCompletion.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": message.text}]
    )
    reply = response.choices[0].message["content"]
    await message.answer(reply)

def start_bot():
    executor.start_polling(dp, skip_updates=True)

# Отдельный поток для Telegram-бота
threading.Thread(target=start_bot).start()

# Старт веб-сервера
if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=int(os.getenv("PORT", 10000)))
