import telebot
from config import token
from logic import get_class


bot = telebot.Telebot(token)


@bot.message_handler(commands= ["start"])
def send_hello(message):
    bot.send_message(message.chat.id, "Hello! It's me! Classificaty! Ask me about birds u wanna classificate!")


@bot.message_handler(commands= ["help"])
def send_hello(message):
    bot.send_message(message.chat.id, "Send me any bird's photo to make it classificated")

@bot.message_handler(content_types= ['photo'])
def send_photo(message):
    file_info = bot.get_file(message.photo[-1].file_id)
    file_name = file_info.file_path.split('/')[-1]
    downloaded_file = bot.download_file(file_info.file_path)
    with open(file_name, 'wb') as new_file:
        new_file.write(downloaded_file)
    class_name, confidence_score = get_class("keras_model.h5", "labels.txt", "sinica-4.jpg")
    bot.send_message(message.chat.id, f"Class: {class_name}, confidence score: {confidence_score:.2f}")


    


bot.polling()