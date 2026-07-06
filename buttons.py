from  telebot.types import ReplyKeyboardMarkup, KeyboardButton

def menu():
    markup = ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    batn1 = KeyboardButton("📚 Maktab darsiklari")
    batn3 = KeyboardButton("🌐 IT course")
    batn4 = KeyboardButton("🧠 IELTS course")
    markup.add(batn1, batn3, batn4)
    return markup

def school_buttons():
    markup = ReplyKeyboardMarkup(resize_keyboard=True, row_width=1)
    for i in range(1,5):
        batn = KeyboardButton(f"📚 {i}-sinf darsliklari")
        markup.add(batn)
    back = KeyboardButton("Go Back")
    markup.add(back)
    return markup

def it_buttons():
    markup = ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)

    batn1 = KeyboardButton("Python")
    batn2 = KeyboardButton("Frontend")
    batn3 = KeyboardButton("Backend")
    back = KeyboardButton("Go Back")

    markup.add(batn1, batn2, batn3, back)
    return markup

def ielts_buttons():
    markup = ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)

    batn1 = KeyboardButton("Listening")
    batn2 = KeyboardButton("Reading")
    batn3 = KeyboardButton("Writing")
    batn4 = KeyboardButton("Speaking")
    back = KeyboardButton("Go Back")

    markup.add(batn1, batn2, batn3, batn4, back)
    return markup