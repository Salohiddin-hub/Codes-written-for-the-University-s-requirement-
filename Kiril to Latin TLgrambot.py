from transliterate import to_cyrillic, to_latin

import telebot
TOKEN = '8279115528:AAGdrfAP7v46es7Jg6dqwO9A1KKe9RfL4A0'
bot = telebot.TeleBot(TOKEN, parse_mode=None) # You can set parse_mode by default. HTML or MARKDOWN
@bot.message_handler(commands=['start'])
def send_welcome(message):
	answer="Assalomu alaykum, welcome!"
	answer+="\nEnter text: "
	bot.reply_to(message, answer)

@bot.message_handler(func=lambda message: True)

def echo_all(message):
	msg=message.text
	answer=lambda msg: to_cyrillic(msg) if msg.isascii() else to_latin(msg)
	
	bot.reply_to(message, answer(msg))
	
bot.infinity_polling()



















# text=input("Enter text: ")
# if text.isascii():
#     print(to_cyrillic(text))
# else:
#     print(to_latin(text))
