import os
import feedparser
import google.generativeai as genai
import asyncio
from telegram import Bot

# جلب المفاتيح من إعدادات GitHub (أمان أكثر)
TELEGRAM_TOKEN = os.getenv('TELEGRAM_TOKEN')
CHANNEL_ID = os.getenv('CHANNEL_ID')
GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')
MY_CHANNEL_NAME = "اسم قناتك هنا" # ضع اسم قناتك للحقوق

genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel('gemini-2.0-flash')

async def fetch_and_post():
    # جلب أخبار الذكاء الاصطناعي (العربية)
    rss_url = "https://news.google.com/rss/search?q=Artificial+Intelligence&hl=ar&gl=SA&ceid=SA:ar"
    feed = feedparser.parse(rss_url)
    
    if not feed.entries:
        print("لا توجد أخبار جديدة.")
        return

    # نأخذ أول خبر (الأحدث)
    entry = feed.entries[0]
    title = entry.title
    source = entry.source.get('title', 'مصدر تقني')

    # طلب الصياغة من Gemini
    prompt = f"""
    أعد صياغة الخبر التالي بأسلوب إبداعي وجذاب لقناة تيليجرام:
    الخبر: {title}
    الشروط:
    1. ابدأ بكلمة 'منورين' بأسلوب ترحيبي.
    2. لا تضع أي روابط أو عناوين URL.
    3. استخدم إيموجي تقنية.
    4. في النهاية اكتب فقط: 'المصدر: {source}'.
    """

    response = model.generate_content(prompt)
    message = f"{response.text}\n\n🚀 تابعوا جديد الذكاء الاصطناعي في قناة {MY_CHANNEL_NAME}"

    # الإرسال لتيليجرام
    bot = Bot(token=TELEGRAM_TOKEN)
    await bot.send_message(chat_id=CHANNEL_ID, text=message)
    print("تم النشر بنجاح!")

if __name__ == "__main__":
    asyncio.run(fetch_and_post())
