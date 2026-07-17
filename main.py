import sqlite3
import random
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, CallbackQueryHandler, filters, ContextTypes

# إعداد قاعدة البيانات
db = sqlite3.connect("mrx_bot.db", check_same_thread=False)
cursor = db.cursor()
cursor.execute("CREATE TABLE IF NOT EXISTS users (user_id INTEGER PRIMARY KEY, name TEXT, random_id TEXT, messages_left INTEGER)")
db.commit()

TOKEN = "8882092498:AAG5iefFGRdUKy6tg8Bg1ohiID8hya-HC5s" # ملاحظة: غيره فوراً
ADMIN_NAME = "ماجد حاكم الدراك"
ADMIN_PASS = "AABBCCDD9999GG"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.message.from_user
    cursor.execute("SELECT * FROM users WHERE user_id = ?", (user.id,))
    if not cursor.fetchone():
        rand_id = ''.join([str(random.randint(0, 9)) for _ in range(5)])
        cursor.execute("INSERT INTO users VALUES (?, ?, ?, ?)", (user.id, user.full_name, rand_id, 5))
        db.commit()
    
    keyboard = [[InlineKeyboardButton("ChatGPT", callback_data='gpt'), InlineKeyboardButton("MRX + WormGPT", callback_data='worm')]]
    await update.message.reply_text("مرحبا بك في MRX + WormGPT\nنحن من صنع مملكة الدراك.. نحن نساعدك في كل شيء.", reply_markup=InlineKeyboardMarkup(keyboard))

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    if text == "/MRX_GPT_API":
        await update.message.reply_text("تحقق من المالك: ارسل (الاسم:كلمةالمرور)")
        return
    
    if ":" in text and ADMIN_NAME in text:
        if ADMIN_PASS in text:
            await update.message.reply_text("تم دخول لوحة تحكم مملكة الدراك. أرسل 'تزويد' لتعديل رسائل أي مستخدم.")
        return
    
    await update.message.reply_text("جاري المعالجة بواسطة WormGPT...")

if __name__ == '__main__':
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), handle_message))
    app.run_polling()
