from telebot import TeleBot
import re
bot = TeleBot('7481757554:AAH9JpULsjGmGpFd1Xhxj2ZSL8JPqvPYC4U')


# manage two command
@bot.message_handler(chat_types=['private'], commands=['start','help'])
def hello_world(message):
    if message.text == '/start':
        bot.send_message(message.chat.id, 'hello, world')
    elif message.text == '/help':
        bot.send_message(message.chat.id, 'چطور میتونم کمک کنم')

bot.polling()        