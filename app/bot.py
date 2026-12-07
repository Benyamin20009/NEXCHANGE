import asyncio
from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton
from .config import settings
from .db import Base, engine, SessionLocal
from .models import Order

dp = Dispatcher()

@dp.message(CommandStart())
async def start(message: Message):
    keyboard = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="🛒 خرید آزمایشی"), KeyboardButton(text="💱 تبدیل آزمایشی")],
            [KeyboardButton(text="📋 سفارش‌های من"), KeyboardButton(text="🌐 English")]
        ],
        resize_keyboard=True
    )
    await message.answer(
        "به NEXCHANGE خوش آمدید.\nاین نسخه فقط نمایشی است و هیچ پول یا ووچری جابه‌جا نمی‌کند.",
        reply_markup=keyboard
    )

@dp.message(F.text.in_({"🛒 خرید آزمایشی", "💱 تبدیل آزمایشی"}))
async def demo_order(message: Message):
    db = SessionLocal()
    try:
        order = Order(
            telegram_user_id=message.from_user.id,
            service="DEMO_VOUCHER",
            side="BUY" if message.text.startswith("🛒") else "EXCHANGE",
            amount="DEMO",
            status="UNDER_REVIEW",
            note="Created by Telegram demo bot; no real transaction."
        )
        db.add(order)
        db.commit()
        db.refresh(order)
        await message.answer(f"سفارش آزمایشی #{order.id} ثبت شد. وضعیت: در انتظار بررسی مدیر.")
    finally:
        db.close()

@dp.message(F.text == "📋 سفارش‌های من")
async def my_orders(message: Message):
    db = SessionLocal()
    try:
        rows = db.query(Order).filter_by(telegram_user_id=message.from_user.id).order_by(Order.id.desc()).limit(10).all()
        if not rows:
            await message.answer("هنوز سفارش آزمایشی ندارید.")
        else:
            await message.answer("\n".join([f"#{x.id} — {x.side} — {x.status}" for x in rows]))
    finally:
        db.close()

async def run_bot():
    if not settings.bot_token:
        print("BOT_TOKEN is empty; Telegram bot polling is disabled.")
        return
    Base.metadata.create_all(bind=engine)
    bot = Bot(token=settings.bot_token)
    try:
        await dp.start_polling(bot)
    finally:
        await bot.session.close()

if __name__ == "__main__":
    asyncio.run(run_bot())
