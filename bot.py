import os
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

TOKEN = os.getenv("BOT_TOKEN")
PORT = int(os.getenv("PORT", "8080"))
PUBLIC_DOMAIN = os.getenv("RAILWAY_PUBLIC_DOMAIN")  # 需要在 Railway 生成 public domain 或加這個變數


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("🤖 機器人已成功啟動！")


def main():
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))

    # webhook_url 會長這樣：https://xxxx.up.railway.app/<TOKEN>
    app.run_webhook(
        listen="0.0.0.0",
        port=PORT,
        url_path=TOKEN,
        webhook_url=f"https://{PUBLIC_DOMAIN}/{TOKEN}",
    )


if __name__ == "__main__":
    main()
