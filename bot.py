import telebot

# حط التوكن اللي خدته من BotFather
TOKEN = "7879331520:AAEC9sFFoavQZJwLB24l5wkqSXtmuyr_6Qw"
bot = telebot.TeleBot(TOKEN)

# لو حد كتب /start أو أبدا
@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, f"مرحبا يا {message.from_user.first_name} 👋\nانت في بوت بيولوجيا جزيئية وطفيليات 🔬🦠")

# لو حد كتب "أبدا"
@bot.message_handler(func=lambda message: message.text == "أبدا")
def start_text(message):
    bot.reply_to(message, f"مرحبا يا {message.from_user.first_name} 👋\nانت في بوت بيولوجيا جزيئية وطفيليات 🔬🦠")

# تشغيل البوت
print("البوت شغال...")
bot.polling()