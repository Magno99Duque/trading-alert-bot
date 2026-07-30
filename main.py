import os
import telebot

# Aquí va el token que te dio BotFather
TOKEN = "8928006721:AAFPszIEOVf_HESzANnx5ZofA4gNGXa7r9g"

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "¡Hola! Bienvenido a tu Bot de Alertas de Trading 🚀. El sistema está activo y listo para operar.")

@bot.message_handler(commands=['estrategias'])
def show_strategies(message):
    bot.reply_to(message, "📊 Aquí podrás ver las estrategias disponibles próximamente (Planes Básico $25, Pro $60, VIP $120).")

print("Bot de trading iniciado correctamente...")
bot.infinity_polling()
