from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes
from telegram import Update

TOKEN = "8882092498:AAG5iefFGRdUKy6tg8Bg1ohiID8hya-HC5s"

def get_response(user_text):
    try:
        with open("botgpt.txt", "r", encoding="utf-8") as f:
            lines = f.readlines()
            for line in lines:
                if ":" in line:
                    key, response = line.split(":", 1)
                    if key.strip() in user_text:
                        return response.strip().replace("\\n", "\n")
        return "أنا WormGPT من مملكة الدراك، لا أفهم سؤالك ولكنني مستعد للمساعدة!"
    except:
        return "حدث خطأ في قراءة ملف الردود."

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_text = update.message.text
    response = get_response(user_text)
    await update.message.reply_text(response, parse_mode='Markdown')

if __name__ == '__main__':
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), handle_message))
    app.run_polling()
