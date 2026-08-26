import asyncio
import logging

from aiogram import Bot, Dispatcher, F
from aiogram.filters import Command, CommandStart
from aiogram.types import BotCommand, KeyboardButton, Message, ReplyKeyboardMarkup

from config import BOT_TOKEN
from knowledge_base import FAQ_RESPONSES

logging.basicConfig(level=logging.INFO)

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

main_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="Услуги"), KeyboardButton(text="Оборудование")],
        [KeyboardButton(text="Сервис"), KeyboardButton(text="Контакты")],
        [KeyboardButton(text="Консультация")],
    ],
    resize_keyboard=True,
    input_field_placeholder="Выберите раздел или задайте вопрос",
)

KEYWORDS = {
    "услуги": ["услуги", "работы", "геодезия", "изыскания"],
    "оборудование": ["оборудование", "прибор", "приборы"],
    "gnss": ["gnss", "gps", "гнсс"],
    "тахеометр": ["тахеометр", "тахеометры"],
    "сервис": ["сервис", "обслуживание", "настройка"],
    "ремонт": ["ремонт", "диагностика", "починить"],
    "контакты": ["контакты", "телефон", "почта", "связь"],
    "адрес": ["адрес", "где находитесь", "где вы", "офис"],
    "топосъемка": ["топосъемка", "топографическая съемка", "съемка"],
    "консультация": ["консультация", "помощь", "подобрать"],
}


def find_response(user_text: str) -> str:
    text = user_text.lower().strip()

    for topic, keywords in KEYWORDS.items():
        if any(keyword in text for keyword in keywords):
            return FAQ_RESPONSES[topic]

    return (
        "Я пока не смог распознать вопрос.\n"
        "Выберите тему в меню или напишите: услуги, оборудование, сервис, контакты."
    )


@dp.message(CommandStart())
async def start_handler(message: Message) -> None:
    await message.answer(
        "Здравствуйте! Я информационный чат-бот компании "
        "«Новые Геодезические Системы».\n\n"
        "Я могу подсказать информацию об услугах, оборудовании, "
        "сервисе и контактах.",
        reply_markup=main_keyboard,
    )


@dp.message(Command("help"))
async def help_handler(message: Message) -> None:
    await message.answer(
        "Доступные темы:\n"
        "• Услуги\n"
        "• Оборудование\n"
        "• Сервис\n"
        "• Контакты\n"
        "• Консультация",
        reply_markup=main_keyboard,
    )


@dp.message(F.text)
async def text_handler(message: Message) -> None:
    response = find_response(message.text)
    await message.answer(response, reply_markup=main_keyboard)


async def main() -> None:
    await bot.set_my_commands(
        [
            BotCommand(command="start", description="Запустить бота"),
            BotCommand(command="help", description="Показать доступные темы"),
        ]
    )

    logging.info("Бот запущен.")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())