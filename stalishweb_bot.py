import os
import asyncio
import logging
from datetime import datetime
from telegram import Bot
from telegram.constants import ParseMode

# ─── CONFIG ───────────────────────────────────────────────
BOT_TOKEN = os.environ.get("BOT_TOKEN", "7836410032:AAH2sMKl1Rh4GKhhAz0NbCvKFME_KcDKh7Y")
CHANNEL_ID = os.environ.get("CHANNEL_ID", "-1001269351281")

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# ─── DEAL TEMPLATES ───────────────────────────────────────
# Yahan apni deals daalo — EarnKaro se link copy karo
DEALS = [
    {
        "title": "🔥 BoAt Rockerz 255 Pro+",
        "original_price": "₹2,990",
        "deal_price": "₹999",
        "discount": "67% OFF",
        "link": "https://earnkaro.com/YAHAN_LINK_DAALO",
        "emoji": "🎧"
    },
    {
        "title": "⚡ Ambrane 10000mAh Power Bank",
        "original_price": "₹1,299",
        "deal_price": "₹499",
        "discount": "62% OFF",
        "link": "https://earnkaro.com/YAHAN_LINK_DAALO",
        "emoji": "🔋"
    },
    {
        "title": "🏠 Milton Water Bottle 1L",
        "original_price": "₹599",
        "deal_price": "₹249",
        "discount": "58% OFF",
        "link": "https://earnkaro.com/YAHAN_LINK_DAALO",
        "emoji": "💧"
    },
]

# ─── FORMAT MESSAGE ───────────────────────────────────────
def format_deal(deal):
    msg = f"""{deal['emoji']} *{deal['title']}*

💰 Deal Price: *{deal['deal_price']}*
~~{deal['original_price']}~~ → *{deal['discount']}*

🛒 [Amazon से खरीदें]({deal['link']})

⚡ _Limited Time Deal — जल्दी करो!_
📢 @stalishweb"""
    return msg

# ─── PROMO MESSAGE ────────────────────────────────────────
PROMO_MSG = """🛍️ *स्टाइलिश वेब — Best Deals Every Day!*

Amazon की सबसे बड़ी deals सबसे पहले यहाँ मिलती हैं।

✅ Daily Deals
✅ Verified Links
✅ Genuine Discounts

👇 Channel join करो और पैसे बचाओ!
📢 @stalishweb"""

# ─── POST DEAL ────────────────────────────────────────────
async def post_deal(bot, deal):
    try:
        msg = format_deal(deal)
        await bot.send_message(
            chat_id=CHANNEL_ID,
            text=msg,
            parse_mode=ParseMode.MARKDOWN,
            disable_web_page_preview=False
        )
        logger.info(f"Deal posted: {deal['title']}")
    except Exception as e:
        logger.error(f"Error posting deal: {e}")

async def post_promo(bot):
    try:
        await bot.send_message(
            chat_id=CHANNEL_ID,
            text=PROMO_MSG,
            parse_mode=ParseMode.MARKDOWN
        )
        logger.info("Promo posted!")
    except Exception as e:
        logger.error(f"Error posting promo: {e}")

# ─── MAIN SCHEDULER ───────────────────────────────────────
async def main():
    bot = Bot(token=BOT_TOKEN)
    logger.info("✅ StylishWeb Bot started!")

    deal_index = 0

    while True:
        now = datetime.now()
        hour = now.hour
        minute = now.minute

        # Morning deals — 9 AM, 11 AM, 1 PM
        # Evening deals — 4 PM, 6 PM, 8 PM
        # Promo — 10 PM
        post_hours = [9, 11, 13, 16, 18, 20]
        promo_hour = 22

        if minute == 0:
            if hour in post_hours:
                deal = DEALS[deal_index % len(DEALS)]
                await post_deal(bot, deal)
                deal_index += 1

            elif hour == promo_hour:
                await post_promo(bot)

        await asyncio.sleep(60)  # check every minute

if __name__ == "__main__":
    asyncio.run(main())
