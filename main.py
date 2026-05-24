import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
from google import genai

# تفعيل نظام تسجيل الأخطاء الخفيف لعدم إبطاء البوت
logging.basicConfig(format='%(asctime)s - %(levelname)s - %(message)s', level=logging.INFO)

# --- التوكنات المجهزة الخاصة بك ---
TELEGRAM_TOKEN = "8307759254:AAE2YPEuiefEyao6wMDWJfiI1cLE86jmr88"
GEMINI_API_KEY = "AIzaSyDjvP8Yhmykw-pGf4KrXkJY7vFnSx63mQY"

# إعداد عميل الذكاء الاصطناعي السريع
ai_client = genai.Client(api_key=GEMINI_API_KEY)

# دالة الترحيب السريعة
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("مرحباً بك! أنا بوت مدعوم بالذكاء الاصطناعي. اسألني أي سؤال وسأجيبك فوراً.")

# دالة استقبال الرسائل المعالجة بسرعة فائقة
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_text = update.message.text
    chat_id = update.effective_chat.id
    
    # إرسال إشارة الـ Typing فوراً بدون تأخير
    await context.bot.send_chat_action(chat_id=chat_id, action="typing")
    
    # الرد المخصص الفوري للمطور شرارة (سريع ومباشر)
    keywords = ["صنعك", "برمجك", "صانعك", "المطور", "سواك"]
    if any(word in user_text for word in keywords):
        await update.message.reply_text("أنا ذكاء اصطناعي صُنعت بواسطة المطور شرارة. ⚡😎")
        return
        
    try:
        # توليد الرد من أسرع نموذج (gemini-2.5-flash)
        response = ai_client.models.generate_content(
            model='gemini-2.5-flash',
            contents=user_text,
        )
        # إرسال الرد للمستخدم مباشرة
        await update.message.reply_text(response.text)
        
    except Exception as e:
        logging.error(f"Error: {e}")
        await update.message.reply_text("عذراً، حدث خطأ أثناء معالجة طلبك. حاول مجدداً لاحقاً.")

def main():
    # بناء التطبيق بأعلى كفاءة واستجابة
    application = Application.builder().token(TELEGRAM_TOKEN).build()

    application.add_handler(CommandHandler("start", start))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    print("البوت يعمل الآن بأقصى سرعة...")
    application.run_polling()

if __name__ == '__main__':
    main()
