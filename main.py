import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_chat.type != "private":
        return

    caption_text = (
        "📌 TIGER ONLINE SERVICE 🐯👋\n"
        "Social Media Service အမျိုးမျိုးကို တစ်နေရာတည်းမှာ ရယူနိုင်ပါပြီ!\n\n"
        "📱 TikTok • Views ✔️ • Likes 👍 • Followers 👥\n"
        "📱 Facebook • Views ✔️ • Likes 👍 • Followers • Content Support ✅\n"
        "📱 YouTube • Views ✔️ • Subscribers 🔔\n"
        "⭐ Telegram • Premium ⭐ • Stars 🌟\n"
        "🟡 WhatsApp ,Telegram Account 💥\n"
        "💫 Netflix Premium, Outline VPN, Canva Lifetime (Edu), Alight Motion Premium, Spotify Premium 👑\n"
        "💥 Fast Service 🤑 သင့်တင့်သောဈေးနှုန်း ✔️ မှာယူရလွယ်ကူ 💎\n\n"
        "TIGER ONLINE SERVICE 🟢 Fast Service 🤑 Join Channel ကိုနှိပ်ပါ 🐯"
    )

    keyboard = [
        [
            InlineKeyboardButton("📢 Join Channel", url="https://t.me/TigerSocialMediaService"),
            InlineKeyboardButton("💬 Admin Contact", url="https://t.me/TigerSocialMediaService")
        ],
        [
            # ဒီနေရာမှာ Telegraph ကရလာတဲ့ Link အမှန်ကို ထည့်ပါ
            InlineKeyboardButton("🔒 Privacy Policy", url="https://telegra.ph/TIGER-SERVICE-08-29-2")
        ]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)

    await update.message.reply_text(
        text=caption_text,
        reply_markup=reply_markup
    )

if __name__ == '__main__':
    TOKEN = "8788099732:AAFWjY08o3aWGbdoaoVopgnBL5KikB6LBC4"  # မိမိ Bot Token အမှန်ထည့်ပါ
    
    app = (
        ApplicationBuilder()
        .token(TOKEN)
        .read_timeout(30)
        .write_timeout(30)
        .connect_timeout(30)
        .build()
    )
    
    app.add_handler(CommandHandler("start", start))
    
    print("Bot is running safely...")
    app.run_polling()
