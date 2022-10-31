# bot_setup.py ########################################
# objetos de uso constante para los callbacks y los message handlers. Declaración del objeto Bot y un markup standard
# usado en casi todas las funciones (menu de inicio de bot)
# declaración de dos objetos de calendario para el registro de fechas
# declaración del contenedor temporal de los identificadores de chats registrados.


# imports #############################################
import telebot
from config import *
from telebot import types
from telebot_calendar import Calendar, CallbackData, SPANISH_LANGUAGE


# bot setup ###########################################
bot = telebot.TeleBot(TELEGRAM_TOKEN)
markup = types.ReplyKeyboardRemove()
keyboard1 = types.ReplyKeyboardMarkup(row_width=2, resize_keyboard=True)
b1 = types.KeyboardButton(text='/solicitarvacaciones')
b2 = types.KeyboardButton(text='/consulta_dias')
b3 = types.KeyboardButton(text='/solicitudpendiente')
b4 = types.KeyboardButton(text='/adminsolicitudes')
b5 = types.KeyboardButton(text='/comentario')
b6 = types.KeyboardButton(text='/start')
keyboard1.add(b6, b1, b2, b3, b4, b5)
calendar = Calendar(language=SPANISH_LANGUAGE)
calendar_1_callback = CallbackData("calendar_1", "action", "year", "month", "day")
calendar_2_callback = CallbackData("calendar_2", "action", "year", "month", "day")
reg_users = []
