import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton
import time
import os

# Настройки
BOT_TOKEN = "8565406108:AAHH7YygYRFyDmXmjeAmQ6AviKdNDVNVzWA"
CHANNEL_ID = "@easeanddelo"  # Например @my_game_channel
GAME_URL = "https://begimotikgipopotamovic-debug.github.io/hamster-game/"  # Ссылка на твою игру

bot = telebot.TeleBot(BOT_TOKEN)

# Функция проверки подписки
def check_subscription(user_id):
    try:
        member = bot.get_chat_member(CHANNEL_ID, user_id)
        return member.status in ['member', 'administrator', 'creator']
    except:
        return False

# Команда /start
@bot.message_handler(commands=['start'])
def start(message):
    user_id = message.from_user.id
    
    # Проверяем подписку
    if check_subscription(user_id):
        # Если подписан - даем кнопку с игрой
        keyboard = InlineKeyboardMarkup()
        game_button = InlineKeyboardButton("🎮 ИГРАТЬ", url=GAME_URL)
        keyboard.add(game_button)
        bot.reply_to(message, "✅ Ты подписан! Добро пожаловать в игру!", reply_markup=keyboard)
    else:
        # Если не подписан - просим подписаться
        keyboard = InlineKeyboardMarkup()
        subscribe_button = InlineKeyboardButton("📢 ПОДПИСАТЬСЯ", url=f"https://t.me/{CHANNEL_ID.replace('@', '')}")
        check_button = InlineKeyboardButton("🔄 ПРОВЕРИТЬ", callback_data="check_sub")
        keyboard.add(subscribe_button)
        keyboard.add(check_button)
        bot.reply_to(message, 
                    "❌ Ты не подписан на канал!\n\n"
                    "1. Нажми кнопку 'ПОДПИСАТЬСЯ'\n"
                    "2. Подпишись на канал\n"
                    "3. Вернись и нажми 'ПРОВЕРИТЬ'",
                    reply_markup=keyboard)

# Обработка кнопки "Проверить"
@bot.callback_query_handler(func=lambda call: call.data == 'check_sub')
def check_callback(call):
    user_id = call.from_user.id
    
    if check_subscription(user_id):
        keyboard = InlineKeyboardMarkup()
        game_button = InlineKeyboardButton("🎮 ИГРАТЬ", url=GAME_URL)
        keyboard.add(game_button)
        bot.edit_message_text(
            "✅ Отлично! Теперь ты подписан!",
            call.message.chat.id,
            call.message.message_id,
            reply_markup=keyboard
        )
    else:
        bot.answer_callback_query(call.id, "❌ Всё еще не подписан!", show_alert=True)

# Запуск бота
if __name__ == "__main__":
    print("Бот запущен...")
    bot.polling(none_stop=True)