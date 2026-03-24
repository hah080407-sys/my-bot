import os
from flask import Flask
from threading import Thread
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

# سيرفر وهمي لتشغيل البوت 24 ساعة
app_flask = Flask('')
@app_flask.route('/')
def home():
    return "البوت شغال!"

def run():
    app_flask.run(host='0.0.0.0', port=8080)

def keep_alive():
    t = Thread(target=run)
    t.start()

# دالة الترحيب
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("ارحب يا عمي")

if __name__ == '__main__':
    TOKEN = os.environ.get('BOT_TOKEN')
    if TOKEN:
        keep_alive()
        application = ApplicationBuilder().token(TOKEN).build()
        application.add_handler(CommandHandler("start", start))
        application.run_polling()
