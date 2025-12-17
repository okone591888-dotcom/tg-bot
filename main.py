import logging
import random
from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, MessageHandler, CommandHandler, filters
from googletrans import Translator

# ====== 在这里粘贴你从 BotFather 拿到的 BOT_TOKEN ======
BOT_TOKEN = "8268142675:AAHr_Gt5lFtHBGivs280BdesGCcbAJBg2TE"

AUTO_REPLY = True
TRANSLATE = True

translator = Translator()

# 简单暧昧回复库（高棉语）
FLIRT_REPLIES = [
    "ខ្ញុំកំពុងធ្វើការតិចតួច តែគិតអំពីអ្នក 😌",
    "ឥឡូវនេះគិតតែអំពីអ្នក 😊",
    "ថ្ងៃនេះធុញបន្តិច តែឃើញសារអ្នកហើយសប្បាយចិត្ត 😏"
]

logging.basicConfig(level=logging.INFO)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("机器人已启动 🤖")

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text

    if TRANSLATE:
        try:
            if translator.detect(text).lang == "zh-cn":
                km = translator.translate(text, dest="km").text
                await update.message.reply_text(km)
                return
        except:
            pass

    if AUTO_REPLY:
        await update.message.reply_text(random.choice(FLIRT_REPLIES))

def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    app.run_polling()

if __name__ == "__main__":
    main()
