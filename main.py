import logging
from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

# ضع التوكن الذي حصلت عليه هنا
TOKEN = 'ضع_هنا_التوكن_الخاص_بك'

# الدالة التي تعمل عند كتابة /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    # إنشاء الأزرار: الزر الأول لتحميل، والثاني رابط للمطور
    keyboard = [
        [InlineKeyboardButton("📥 تحميل التطبيق الآن", callback_data='download')],
        [InlineKeyboardButton("👨‍💻 حساب المطور", url='https://t.me/YourUsername')],
        [InlineKeyboardButton("🌍 قناتنا", url='https://t.me/YourChannel')]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await update.message.reply_text(
        "مرحباً بك! اضغط على الزر أدناه للحصول على التطبيق مباشرة.",
        reply_markup=reply_markup
    )

# الدالة التي تعالج الضغط على زر التحميل
async def handle_buttons(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == 'download':
        # وصف التطبيق
        caption_text = "✅ **اسم التطبيق:** النسخة الاحترافية\n\n📝 **الوصف:** هذا التطبيق يتيح لك الوصول لجميع المميزات مجاناً.\n\n📥 **الحجم:** 15 ميجابايت"
        
        # إرسال الملف (افترضنا أن اسم الملف app.apk وهو موجود بجانب الكود)
        with open('app.apk', 'rb') as app_file:
            await query.message.reply_document(
                document=app_file,
                caption=caption_text,
                parse_mode='Markdown'
            )

def main():
    # بناء البوت وتجهيزه
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(handle_buttons))
    
    print("البوت يعمل الآن...")
    app.run_polling()

if __name__ == '__main__':
    main()
