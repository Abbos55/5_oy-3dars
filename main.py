
from telebot import TeleBot
from telebot.types import Message, BotCommand

from buttons import menu, school_buttons, it_buttons, ielts_buttons

bot = TeleBot("8905020962:AAHw5Mri6Vz-HLdavMMUXkWEOaOzQNgTUMU")

bot.set_my_commands(commands=[
    BotCommand('start', 'Botni ishga tushirish'),
    BotCommand('help', 'Yordam ?'),
])

@bot. message_handler(commands=['start'])
def start(message: Message):
    chat_id = message.chat.id
    full_name = message.from_user.full_name
    bot.send_message(chat_id, f"Xush kelibsiz Abbosbek {full_name}",
                     reply_markup=menu())

@bot. message_handler(commands=['help'])
def help(message: Message):
    chat_id = message.chat.id
    bot.send_message(chat_id, f"Adminga murojat qiling --> @axi0424")

@bot.message_handler(content_types=['photo'])
def photo(message: Message):
    chat_id = message.chat.id
    print(message.photo)


@bot.message_handler(func=lambda message: message.text == "📚 Maktab darsiklari")
def reaction_to_school_subjects(message: Message):
    chat_id = message.chat.id
    bot.send_message(chat_id, "Maktab darsiklari", reply_markup=school_buttons())



@bot.message_handler(func=lambda message: message.text == "Go Back")
def go_back(message: Message):
    chat_id = message.chat.id
    bot.send_message(chat_id, "Asosiy sahifa ", reply_markup=menu())

@bot.message_handler(func=lambda message: message.text == "🌐 IT course")
def it_course(message: Message):
    chat_id = message.chat.id
    bot.send_message(chat_id, "IT Course", reply_markup=it_buttons())

@bot.message_handler(func=lambda message: message.text == "🧠 IELTS course")
def ielts_course(message: Message):
    chat_id = message.chat.id
    bot.send_message(chat_id, "IELTS Course", reply_markup=ielts_buttons())


@bot.message_handler(func=lambda message: "-sinf darsliklari" in message.text)
def sinf_darsliklari(message: Message):
    chat_id = message.chat.id

    match message.text:
        case "📚 1-sinf darsliklari":
            bot.send_photo(chat_id, open("1.jpg", "rb"))
            bot.send_document(chat_id, open("1.pdf", "rb"))

        case "📚 2-sinf darsliklari":
            bot.send_photo(chat_id, open("2.jpg", "rb"))
            bot.send_document(chat_id, open("2.pdf", "rb"))

        case "📚 3-sinf darsliklari":
            bot.send_photo(chat_id, open("3.jpg", "rb"))
            bot.send_document(chat_id, open("3.pdf", "rb"))

        case "📚 4-sinf darsliklari":
            bot.send_photo(chat_id, open("4.jpg", "rb"))
            bot.send_document(chat_id, open("4.pdf", "rb"))




bot.infinity_polling()