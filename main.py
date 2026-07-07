import os
import requests
from aiogram import Bot, Dispatcher, types, executor

# دریافت توکن‌ها از تنظیمات Railway (که بعداً وارد می‌کنیم)
TELEGRAM_TOKEN = os.environ.get("TELEGRAM_TOKEN")
BALE_TOKEN = os.environ.get("BALE_TOKEN")

# در قسمت زیر، آیدی کانال بله خود را با @ بنویسید
BALE_CHAT_ID = "@zerocollection" 

bot = Bot(token=TELEGRAM_TOKEN)
dp = Dispatcher(bot)

@dp.message_handler()
async def forward_to_bale(message: types.Message):
    # این کد متن پیام شما را از تلگرام می‌خواند
    text = message.text
    
    # و آن را به بله ارسال می‌کند
    if text:
        url = f"https://tapi.bale.ai/bot{BALE_TOKEN}/sendMessage"
        payload = {"chat_id": BALE_CHAT_ID, "text": text}
        requests.post(url, json=payload)

if name == 'main':
    executor.start_polling(dp)