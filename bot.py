import telebot
from telebot import types

TOKEN = "8406543967:AAGm250GocsO0o44saShZVD3gL4G4mCTw0I"
CHANNEL_ID = -1000000000000  # пока временно

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    markup = types.InlineKeyboardMarkup()
    btn_yes = types.InlineKeyboardButton("Да, мне есть 18", callback_data="yes18")
    btn_no = types.InlineKeyboardButton("Нет", callback_data="no18")
    markup.add(btn_yes, btn_no)

    bot.send_message(
        message.chat.id,
        "Вам исполнилось 18 лет?",
        reply_markup=markup
    )

@bot.callback_query_handler(func=lambda call: True)
def callback(call):
    if call.data == "yes18":
        invite_link = bot.create_chat_invite_link(
            CHANNEL_ID,
            member_limit=1
        )
        bot.send_message(
            call.message.chat.id,
            f"Вот ваша ссылка для входа:\n{invite_link.invite_link}"
        )

    elif call.data == "no18":
        bot.send_message(
            call.message.chat.id,
            "Доступ разрешён только лицам старше 18 лет."
        )

bot.polling()
