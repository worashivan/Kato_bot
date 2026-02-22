import os
import telebot
from telebot import types
import json

TOKEN = os.environ["8599659770:AAGE2Pci3J4S4MC5cEtx51hTdXvH01i1-fQ"]
CHANNEL_ID = os.environ["testingyourass"]
ADMIN_ID = int(os.environ["973823167"])

USED_FILE = "used_users.json"
WRONG_FILE = "wrong_clicks.json"

bot = telebot.TeleBot(TOKEN)

# Загружаем использованные ID
if os.path.exists(USED_FILE):
    with open(USED_FILE, "r") as f:
        used_users = json.load(f)
else:
    used_users = {}

# Загружаем данные о тех, кто нажал "нет"
if os.path.exists(WRONG_FILE):
    with open(WRONG_FILE, "r") as f:
        wrong_users = json.load(f)
else:
    wrong_users = {}

def save_used():
    with open(USED_FILE, "w") as f:
        json.dump(used_users, f)

def save_wrong():
    with open(WRONG_FILE, "w") as f:
        json.dump(wrong_users, f)

@bot.message_handler(commands=['start'])
def start(message):
    markup = types.InlineKeyboardMarkup()
    btn_yes = types.InlineKeyboardButton("Да, мне есть 18", callback_data="yes18")
    btn_no = types.InlineKeyboardButton("Нет", callback_data="no18")
    markup.add(btn_yes, btn_no)
    bot.send_message(
        message.chat.id,
        "Вам исполнилось 18 лет? (Выберите один вариант)",
        reply_markup=markup
    )

@bot.callback_query_handler(func=lambda call: True)
def callback(call):
    user_id = str(call.from_user.id)
    username = call.from_user.username or f"{call.from_user.first_name} {call.from_user.last_name or ''}"

    # Если уже выбирал, запрещаем повторный выбор
    if user_id in used_users or user_id in wrong_users:
        bot.answer_callback_query(call.id, "Вы уже сделали свой выбор.")
        return

    if call.data == "yes18":
        invite_link = bot.create_chat_invite_link(
            CHANNEL_ID,
            member_limit=1
        )
        used_users[user_id] = invite_link.invite_link
        save_used()
        bot.edit_message_reply_markup(call.message.chat.id, call.message.message_id, reply_markup=None)  # убираем кнопки
        bot.send_message(
            call.message.chat.id,
            f"Вот ваша одноразовая ссылка:\n{invite_link.invite_link}"
        )

    elif call.data == "no18":
        wrong_users[user_id] = {"username": username}
        save_wrong()
        bot.edit_message_reply_markup(call.message.chat.id, call.message.message_id, reply_markup=None)  # убираем кнопки
        # уведомляем тебя о нажатии "Нет"
        bot.send_message(
            ADMIN_ID,
            f"Пользователь {username} ({user_id}) нажал 'Нет'."
        )

bot.polling()
