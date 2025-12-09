import os
import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import WebAppInfo, FSInputFile
from aiogram import F
from docxtpl import DocxTemplate
from dotenv import load_dotenv

load_dotenv()

bot = Bot(token=os.getenv("BOT_TOKEN"))
dp = Dispatcher()

# Главное меню
keyboard = types.ReplyKeyboardMarkup(
    keyboard=[[ 
        types.KeyboardButton(
            text="Заполнить АОСР",
           web_app=WebAppInfo(url="https://moodier-unsartorially-napoleon.ngrok-free.dev/web/index.html")  # пока временно любой url
        )
    ]],
    resize_keyboard=True
)

@dp.message(Command("start"))
async def start(message: types.Message):
    await message.answer(
        "Привет! Я генерирую исполнительную документацию. Ты можешь отправить мне свой запрос текстом или голосовым сообщением или воспользоваться конструктором.",
        reply_markup=keyboard
    )

@dp.message(F.web_app_data)
async def webapp_handler(message: types.Message):
    import json
    from docxtpl import DocxTemplate
    from aiogram.types import FSInputFile
    import os

    data = json.loads(message.web_app_data.data)

    # Подставляем данные в шаблон
    doc = DocxTemplate("./templates/template_AOSR.docx")
    doc.render({
        "object_name": data.get("object_name", "—"),
        "work_type": data.get("work_type", "—"),
        "date": data.get("date", "—"),
        "fio": data.get("fio", "—")
    })

    # Сохраняем готовый файл
    filename = f"АОСР_{data.get('object_name', 'объект').replace(' ', '_')[:20]}.docx"
    doc.save(filename)

    # Отправляем пользователю
    await message.answer("Готово! Вот твой АОСР ↓")
    await message.answer_document(FSInputFile(filename, filename=filename))

    # Удаляем файл с диска (чтобы не захламлять)
    os.remove(filename)

async def main():
    print("Бот запущен")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())