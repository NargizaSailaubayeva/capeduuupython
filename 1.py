import telebot
import requests

TELEGRAM_TOKEN = "8243951272:AAGV4ZoDn__ZO45KqN8lNrfEAsJIJzmAiaQ"
API_KEY = "d8a4537952b84379b2951424252108"

bot = telebot.TeleBot(TELEGRAM_TOKEN)

def get_weather(city):
    url = f"http://api.weatherapi.com/v1/current.json?key={API_KEY}&q={city}&aqi=no"
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        city_name = data['location']['name']
        temp = data['current']['temp_c']
        condition = data['current']['condition']['text']
        humidity = data['current']['humidity']
        wind_speed = data['current']['wind_kph']
        return (f"Погода в {city_name}:\n"
                f"Температура: {temp}°C\n"
                f"Состояние: {condition}\n"
                f"Влажность: {humidity}%\n"
                f" Ветер: {wind_speed} км/ч")
    else:
        return " Не удалось получить данные о погоде. Проверьте название города."

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.send_message(message.chat.id,
                     "Здравствуйте! Я бот для погоды.\n"
                     "Напишите мне название города (на английском), и я скажу вам текущую погоду.")

@bot.message_handler(content_types=['text'])
def send_weather(message):
    city = message.text.strip()
    weather_report = get_weather(city)
    bot.reply_to(message, weather_report)

bot.polling()
