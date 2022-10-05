import threading
from config import *
from Flavour_Text import *
import telebot
from telebot import types
import pyodbc
import datetime
from telebot_calendar import Calendar, CallbackData, SPANISH_LANGUAGE
import numpy as np
import temp_file_handler as tf
import stickers as st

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


# Funciones de uso general ###############################
# noinspection PyShadowingNames
def check_pending(id_usr):
    try:
        conn7 = pyodbc.connect(
            'Driver={SQL Server};'
            'Server=192.168.223.2;'
            'Database=GLSYS_WatchDog;'
            'UID=GROBERLE;'
            'PWD=Grober1;'
        )
        cursor7 = conn7.cursor()
        query7 = "SELECT id_solicitud FROM [GLSYS_WatchDog].dbo.[GLSYS_Vacaciones_tl] WHERE id_solicitud like'"\
                 + str(id_usr) + "%' AND Status = 'P';"
        cursor7.execute(query7)
        row7 = cursor7.fetchone()
        cursor7.close()
        conn7.close()
        if row7:
            return True
        else:
            return False
    except Exception as e19:
        bot.send_message(id_usr, Error_gen, reply_markup=keyboard1)
        bot.send_message(CHAT_LOGGER, "Error Generado en " + str(check_pending.__name__) + " " + str(e19) +
                         "Para usuario ")
        print(e19)


def reg_solicitud(id_usr):
    try:
        bot.send_chat_action(id_usr, "typing")
        now = datetime.datetime.now()
        data_container = tf.temp_data_get(str(id_usr))
        id_sol = str(id_usr) + str(now.year)+str(now.month)+str(now.day)+str(now.hour)+str(now.minute)+str(now.second)
        conn1 = pyodbc.connect(
            'Driver={SQL Server};'
            'Server=192.168.223.2;'
            'Database=GLSYS_WatchDog;'
            'UID=GROBERLE;'
            'PWD=Grober1;'
        )
        cursor1 = conn1.cursor()
        # time.sleep(1)
        query1 = "SELECT id_empleado FROM [GLSYS_WatchDog].dbo.[GLSYS_Empleados_telegram] WHERE Telegram_chat_id = " \
            "'" + str(id_usr) + "';"
        cursor1.execute(query1)
        emp_id = cursor1.fetchone()
        query1 = "INSERT INTO [GLSYS_WatchDog].dbo.[GLSYS_Vacaciones_tl] VALUES('" + id_sol + "', " \
                 + str(emp_id.id_empleado) + "" \
            ", cast (SYSDATETIME() AS DATE), '" + str(data_container[1]) + "','" + str(data_container[2]) + "'," + \
                 str(data_container[3]) + ", '" + data_container[4] + "', 'P' );"
        print(query1)
        cursor1.execute(query1)
        cursor1.commit()
        cursor1.close()
        conn1.close()
        tf.temp_file_finish(str(id_usr))
        bot.send_sticker(id_usr, st.s_smile)
        bot.send_message(id_usr, Sol_end, reply_markup=keyboard1)
    except Exception as e0:
        bot.send_message(id_usr, Error_gen, reply_markup=keyboard1)
        bot.send_message(CHAT_LOGGER, "Error Generado en " + str(reg_solicitud.__name__) + " " + str(e0) +
                         "Para usuario ")
        print(e0)


def check_user(uuid):
    try:
        if uuid in reg_users:
            return True
        else:
            return False
    except Exception as e1:
        bot.send_message(CHAT_LOGGER, "Error Generado en " + str(check_user.__name__) + " " + str(e1) + "Para usuario ")
        print(e1)
        return False


def motivo_reg(message):
    #    data_holder.insert(3, message.text
    try:
        if len(str(message.text)) < 543:
            tf.temp_data_writer(str(message.chat.id), str(message.text), DATA_CONTAINER_END)
            confirmar_markup = types.InlineKeyboardMarkup(row_width=2)
            b_si = types.InlineKeyboardButton("Todo es correcto :)", callback_data="si_m")
            b_no = types.InlineKeyboardButton("Espera! quiero cambiar algo :P", callback_data="no_m")
            b_cancel = types.InlineKeyboardButton("Cambie de opinion, se cancela todo!!", callback_data="p_cancel")
            confirmar_markup.add(b_si, b_no, b_cancel)
            bot.send_message(message.chat.id, Sol_mot_c, reply_markup=confirmar_markup)
        else:
            confirmar_markup = types.InlineKeyboardMarkup(row_width=2)
            b_si = types.InlineKeyboardButton("Entendido!", callback_data="si_d")
            b_cancel = types.InlineKeyboardButton("Cambie de opinion, se cancela todo!!", callback_data="p_cancel")
            confirmar_markup.add(b_si, b_cancel)
            bot.send_message(message.chat.id, Sol_mot_toolong + str(len(str(message.text))),
                             reply_markup=confirmar_markup)
    except Exception as e2:
        bot.send_message(message.chat.id, Error_gen, reply_markup=keyboard1)
        bot.send_message(CHAT_LOGGER, "Error Generado en " + str(motivo_reg.__name__) + " " + str(e2) + "Para usuario ")
        print(e2)


def sqlquery(query2):
    conn2 = pyodbc.connect(
        'Driver={SQL Server};'
        'Server=192.168.223.2;'
        'Database=GLSYS_WatchDog;'
        'Trusted_Connection=yes;'
    )
    cursor2 = conn2.cursor()
    # time.sleep(1)
    cursor2.execute(query2)
    cursor2.commit()
    cursor2.close()
    conn2.close()


def reg_contact(message):
    try:
        raw_pnumber = message.contact.phone_number
        print(raw_pnumber)
        raw_pnumber = raw_pnumber.strip('+')
        number_container = raw_pnumber.split('52')
        number = number_container[1]
        query2 = "SELECT id_empleado, Nombres, Teléfono, Activo,Telegram_chat_id, Telegram_user_id FROM" \
            " [GLSYS_WatchDog].dbo.[GLSYS_Empleados_telegram] WHERE Teléfono = '" \
                 + number + "';"
        conn2 = pyodbc.connect(
            'Driver={SQL Server};'
            'Server=192.168.223.2;'
            'Database=GLSYS_WatchDog;'
            'UID=GROBERLE;'
            'PWD=Grober1;'
        )
        cursor2 = conn2.cursor()
        # time.sleep(1)
        cursor2.execute(query2)
        row1 = cursor2.fetchone()
        if row1:
            bot.send_sticker(message.chat.id, st.s_hi)
            bot.send_message(message.chat.id, "Hola " + row1.Nombres + u'\U0001F64B\U0000200D\U00002640\U0000FE0F' +
                             " bienvenido de nuevo", reply_markup=markup)
            if row1.Telegram_user_id is None or row1.Telegram_chat_id is None:
                query2 = "Update [GLSYS_WatchDog].dbo.[GLSYS_Empleados_telegram] SET Telegram_chat_id = '" \
                         + str(message.chat.id) + "', Telegram_user_id='" + str(message.contact.user_id) + \
                        "' WHERE Teléfono = '" + number + "';"
                # print(query)
                cursor2.execute(query2)
                bot.send_message(message.chat.id, "Lo siento, me faltaban algunos datos tuyos, pero todo está "
                                                  "resuelto ahora " + u'\U0001F481\U0000200D\U00002640\U0000FE0F',
                                 reply_markup=keyboard1)
                bot.send_sticker(message.chat.id, st.s_hi)
                reg_users.append(message.chat.id)
        else:
            bot.send_sticker(message.chat.id, st.s_wtf)
            bot.send_message(message.chat.id, "Lo siento, no te reconozco " +
                             u'\U0001F937\U0000200D\U00002640\U0000FE0F' +
                             " Puedes contactar a recursos humanos para que te ayuden " +
                             u'\U0001F44B', reply_markup=markup)
        cursor2.commit()
        cursor2.close()
        conn2.close()
    except Exception as e3:
        bot.send_message(message.chat.id, Error_gen, reply_markup=keyboard1)
        bot.send_message(CHAT_LOGGER, "Error Generado en " + str(reg_contact.__name__) + " " + str(e3) +
                         "Para usuario ")
        print(e3)


# Manejadores de mensajes ################################################
@bot.message_handler(commands=["reinicio"])
def cmd_reinicio(message):
    try:
        if check_user(str(message.chat.id)):
            if tf.temp_file_exist(str(message.chat.id)):
                tf.temp_file_finish(str(message.chat.id))
                bot.send_message(message.chat.id, Reinicio, reply_markup=keyboard1)
            else:
                bot.send_message(message.chat.id, Reinicio_nn, reply_markup=keyboard1)
        else:
            bot.send_sticker(message.chat.id, st.s_nope)
            bot.send_message(message.chat.id, Error_pending, reply_markup=keyboard1)
    except Exception as err:
        bot.send_message(message.chat.id, Error_gen, reply_markup=keyboard1)
        bot.send_message(CHAT_LOGGER, "Error Generado en " + str(cmd_reinicio.__name__) + " " + str(err) +
                         " Para usuario ")
        print(err)


@bot.message_handler(commands=["start"])
def cmd_start(message):
    try:
        query3 = "SELECT Telegram_chat_id, Nombres FROM [GLSYS_WatchDog].dbo.[GLSYS_Empleados_telegram] WHERE " \
                "Telegram_chat_id = '" + str(message.chat.id) + "';"
        conn3 = pyodbc.connect(
            'Driver={SQL Server};'
            'Server=192.168.223.2;'
            'Database=GLSYS_WatchDog;'
            'UID=GROBERLE;'
            'PWD=Grober1;'
        )
        cursor3 = conn3.cursor()
        # time.sleep(1)
        cursor3.execute(query3)
        row2 = cursor3.fetchone()
        if row2:
            bot.send_chat_action(message.chat.id, "typing")
            bot.send_sticker(message.chat.id, st.s_hi)
            bot.send_message(message.chat.id, "Hola de nuevo " + row2.Nombres + Bienvenida, reply_markup=keyboard1)
        else:
            bot.send_chat_action(message.chat.id, "typing")
            keyboard = types.ReplyKeyboardMarkup(row_width=1, resize_keyboard=True)
            button_phone = types.KeyboardButton(text="Enviar Contacto", request_contact=True)
            keyboard.add(button_phone)  # Add this button
            bot.send_sticker(message.chat.id, st.s_hi)
            bot.send_message(message.chat.id, Bienvenida_notreg, reply_markup=keyboard, parse_mode="html")
    except Exception as e4:
        bot.send_message(message.chat.id, Error_gen, reply_markup=keyboard1)
        bot.send_message(CHAT_LOGGER, "Error Generado en " + str(cmd_start.__name__) + " " + str(e4) + "Para usuario ")
        print(e4)


""""" Con filtro para una solicitud por ususario
@bot.message_handler(commands=["solicitarvacaciones"])
def solicitarvacaciones_cmd(message):
    try:
        if check_user(str(message.chat.id)):
            if not check_pending(str(message.chat.id)):
                if not tf.temp_file_exist(str(message.chat.id)):
                    bot.send_chat_action(message.chat.id, "typing")
                    bot.send_message(message.chat.id, Sol_inicio, reply_markup=markup)
                    # data_holder.insert(0, str(message.chat.id))
                    tf.temp_data_setup(str(message.chat.id))
                    now = datetime.datetime.now()  # Get the current date
                    bot.send_message(
                        message.chat.id,
                        "Elige una Fecha",
                        reply_markup=calendar.create_calendar(
                            name=calendar_1_callback.prefix,
                            year=now.year,
                            month=now.month,  # Specify the NAME of your calendar
                        ),
                    )
                else:
                    bot.send_chat_action(message.chat.id, "typing")
                    bot.send_message(message.chat.id, Error_commnad)
            else:
                bot.send_sticker(message.chat.id, st.s_nope)
                bot.send_message(message.chat.id, Error_pending, reply_markup=keyboard1)
        else:
            bot.send_message(message.chat.id, usr_denied)
    except Exception as e4:
        bot.send_message(message.chat.id, Error_gen, reply_markup=keyboard1)
        bot.send_message(CHAT_LOGGER, "Error Generado en " + str(solicitarvacaciones_cmd.__name__) + " " + str(e4) +
                         "Para usuario ")
        print(e4)
"""

@bot.message_handler(commands=["solicitarvacaciones"])
def solicitarvacaciones_cmd(message):
    try:
        if check_user(str(message.chat.id)):
            if not check_pending(str(message.chat.id)):
                if not tf.temp_file_exist(str(message.chat.id)):
                    bot.send_chat_action(message.chat.id, "typing")
                    bot.send_message(message.chat.id, Sol_inicio, reply_markup=markup)
                    # data_holder.insert(0, str(message.chat.id))
                    tf.temp_data_setup(str(message.chat.id))
                    now = datetime.datetime.now()  # Get the current date
                    bot.send_message(
                        message.chat.id,
                        "Elige una Fecha",
                        reply_markup=calendar.create_calendar(
                            name=calendar_1_callback.prefix,
                            year=now.year,
                            month=now.month,  # Specify the NAME of your calendar
                        ),
                    )
                else:
                    bot.send_chat_action(message.chat.id, "typing")
                    bot.send_message(message.chat.id, Error_commnad)
            else:
                bot.send_sticker(message.chat.id, st.s_nope)
                bot.send_message(message.chat.id, Error_pending, reply_markup=keyboard1)
        else:
            bot.send_message(message.chat.id, usr_denied)
    except Exception as e4:
        bot.send_message(message.chat.id, Error_gen, reply_markup=keyboard1)
        bot.send_message(CHAT_LOGGER, "Error Generado en " + str(solicitarvacaciones_cmd.__name__) + " " + str(e4) +
                         "Para usuario ")
        print(e4)


@bot.message_handler(commands=["consulta_dias"])
def consulta_dias_cmd(message):
    try:
        if check_user(str(message.chat.id)):
            bot.send_message(message.chat.id, Placeholder)
        else:
            bot.send_sticker(message.chat.id, st.s_nope)
            bot.send_message(message.chat.id, usr_denied)
    except Exception as e5:
        bot.send_message(message.chat.id, Error_gen, reply_markup=keyboard1)
        bot.send_message(CHAT_LOGGER, "Error Generado en " + str(consulta_dias_cmd.__name__) + " " + str(e5) +
                         "Para usuario ")
        print(e5)


@bot.message_handler(commands=["solicitudpendiente"])
def solicitudpendiente_cmd(message):
    try:
        if check_user(str(message.chat.id)):
            conn8 = pyodbc.connect(
                'Driver={SQL Server};'
                'Server=192.168.223.2;'
                'Database=GLSYS_WatchDog;'
                'UID=GROBERLE;'
                'PWD=Grober1;'
            )
            cursor8 = conn8.cursor()
            query7 = "SELECT id_solicitud, Fecha_solicitud, Fecha_inicio, Fecha_fin, Num_dias, Motivo FROM" \
                     " [GLSYS_WatchDog].dbo.[GLSYS_Vacaciones_tl] WHERE id_solicitud like'" \
                     + str(message.chat.id) + "%' AND Status = 'P';"
            cursor8.execute(query7)
            row8 = cursor8.fetchone()
            # print(row8)
            cursor8.close()
            conn8.close()
            if row8:
                bot.send_chat_action(message.chat.id, "typing")
                bot.send_message(message.chat.id, Sol_pending_1 + "\nFecha de Solicitud: " + str(row8.Fecha_solicitud) +
                                 "\nFecha de inicio: " + str(row8.Fecha_inicio) + "\nFecha de reincoporación: " +
                                 str(row8.Fecha_fin) + "\nTotal de días: " + str(row8.Num_dias) + "\nPor el motivo: " +
                                 str(row8.Motivo) + "\n" + Sol_pending_2)
                confirmar_markup = types.InlineKeyboardMarkup(row_width=2)
                b_si = types.InlineKeyboardButton("Si!", callback_data="si_spc")
                b_no = types.InlineKeyboardButton("No, Solo quería revisar", callback_data="no_spc")
                confirmar_markup.add(b_si, b_no)
                bot.send_message(message.chat.id, "¿Quieres Cancelarla?", reply_markup=confirmar_markup)
            else:
                bot.send_chat_action(message.chat.id, "typing")
                bot.send_message(message.chat.id, Sol_pending_null)
        else:
            bot.send_chat_action(message.chat.id, "typing")
            bot.send_sticker(message.chat.id, st.s_nope)
            bot.send_message(message.chat.id, usr_denied)
    except Exception as e5:
        bot.send_chat_action(message.chat.id, "typing")
        bot.send_message(message.chat.id, Error_gen, reply_markup=keyboard1)
        bot.send_message(CHAT_LOGGER, "Error Generado en " + str(solicitudpendiente_cmd.__name__) + " " + str(e5) +
                         "Para usuario ")
        print(e5)


@bot.message_handler(commands=["adminsolicitudes"])
def adminsolicitudes_cmd(message):
    try:
        if check_user(str(message.chat.id)):
            bot.send_message(message.chat.id, Placeholder)
        else:
            bot.send_sticker(message.chat.id, st.s_nope)
            bot.send_message(message.chat.id, usr_denied)
    except Exception as e6:
        bot.send_message(message.chat.id, Error_gen, reply_markup=keyboard1)
        bot.send_message(CHAT_LOGGER, "Error Generado en " + str(adminsolicitudes_cmd.__name__) + " " + str(e6) +
                         "Para usuario ")
        print(e6)


@bot.message_handler(commands=["comentario"])
def comentario_cmd(message):
    try:
        if check_user(str(message.chat.id)):
            bot.send_message(message.chat.id, Placeholder)
        else:
            bot.send_sticker(message.chat.id, st.s_nope)
            bot.send_message(message.chat.id, usr_denied)
    except Exception as e7:
        bot.send_message(message.chat.id, Error_gen, reply_markup=keyboard1)
        bot.send_message(CHAT_LOGGER, "Error Generado en " + str(comentario_cmd.__name__) + " " + str(e7) +
                         "Para usuario ")
        print(e7)


@bot.message_handler(commands=["hola"])
def hola_egg(message):
    try:
        bot.send_chat_action(message.chat.id, "record_voice")
        bot.send_sticker(message.chat.id, st.s_egg_1)
        bot.send_audio(chat_id=message.chat.id, audio=open("./Resources/Hola.mp3", "rb"), caption="Hola")
    except Exception as e8:
        bot.send_message(message.chat.id, Error_gen, reply_markup=keyboard1)
        bot.send_message(CHAT_LOGGER, "Error Generado en " + str(hola_egg.__name__) + " " + str(e8) + "Para usuario ")
        print(e8)


@bot.message_handler(content_types=["text"])
def text_received(message):
    try:
        if not message.text.startswith('/'):
            query4 = "SELECT Telegram_chat_id, Nombres FROM [GLSYS_WatchDog].dbo.[GLSYS_Empleados_telegram] WHERE " \
                    "Telegram_chat_id = '" + str(message.chat.id) + "';"
            conn4 = pyodbc.connect(
                'Driver={SQL Server};'
                'Server=192.168.223.2;'
                'Database=GLSYS_WatchDog;'
                'UID=GROBERLE;'
                'PWD=Grober1;'
            )
            cursor4 = conn4.cursor()
            # time.sleep(1)
            cursor4.execute(query4)
            row3 = cursor4.fetchone()
            if row3:
                bot.send_chat_action(message.chat.id, "typing")
                bot.send_sticker(message.chat.id, st.s_hi)
                bot.send_message(message.chat.id, "Hola de nuevo " + row3.Nombres + Bienvenida, reply_markup=keyboard1)
            else:
                bot.send_chat_action(message.chat.id, "typing")
                bot.send_sticker(message.chat.id, st.s_hi)
                bot.send_message(message.chat.id, Bienvenida_alt, reply_markup=markup)
    except Exception as e8:
        bot.send_message(message.chat.id, Error_gen, reply_markup=keyboard1)
        bot.send_message(CHAT_LOGGER, "Error Generado en " + str(text_received.__name__) + " " + str(e8) +
                         "Para usuario ")
        print(e8)


@bot.message_handler(content_types=["contact"])
def contact_received(message):
    try:
        bot.send_chat_action(message.chat.id, "typing")
        reg_contact(message)
    except Exception as e9:
        bot.send_message(message.chat.id, Error_gen, reply_markup=keyboard1)
        bot.send_message(CHAT_LOGGER, "Error Generado en " + str(contact_received.__name__) + " " + str(e9) +
                         "Para usuario ")
        print(e9)


# callbacks #################################################
@bot.callback_query_handler(func=lambda call: call.data.startswith(calendar_1_callback.prefix))
def callback_inline(call: types.CallbackQuery):
    try:
        bot.send_chat_action(call.from_user.id, "typing")
        now = datetime.datetime.now()
        # At this point, we are sure that this calendar is ours. So we cut the line by the separator of our calendar
        name, action, year, month, day = call.data.split(calendar_1_callback.sep)
        # Processing the calendar. Get either the date or None if the buttons are of a different type
        date = calendar.calendar_query_handler(
            bot=bot, call=call, name=name, action=action, year=year, month=month, day=day
        )

        if action == "DAY":
            bot.send_message(
                chat_id=call.from_user.id,
                text=f"Has elegido {date.strftime('%d-%m-%Y')}",
            )
            # data_holder.insert(1, date.strftime('%Y-%m-%d'))
            tf.temp_data_writer(str(call.from_user.id), date.strftime('%Y-%m-%d'), DATA_DIVIDER)
            bot.send_message(call.from_user.id, Sol_seg)
            bot.send_message(
                call.from_user.id,
                "Elige una Fecha",
                reply_markup=calendar.create_calendar(
                    name=calendar_2_callback.prefix,
                    year=now.year,
                    month=now.month,  # Specify the NAME of your calendar
                ),
            )
            # print(f"{calendar_1_callback}: Day: {date.strftime('%d.%m.%Y')}")
        elif action == "CANCEL":
            # data_holder.clear()
            tf.temp_file_finish(str(call.from_user.id))
            bot.send_message(
                chat_id=call.from_user.id,
                text="Proceso Cancelado",
                reply_markup=keyboard1
            )
            # print(f"{calendar_1_callback}: Cancellation")
    except Exception as e10:
        bot.send_message(call.from_user.id, Error_gen, reply_markup=keyboard1)
        bot.send_message(CHAT_LOGGER, "Error Generado en " + str(callback_inline.__name__) + " " + str(e10) +
                         "Para usuario ")
        print(e10)


@bot.callback_query_handler(func=lambda call: call.data.startswith(calendar_2_callback.prefix))
def callback_inline(call: types.CallbackQuery):
    try:
        bot.send_chat_action(call.from_user.id, "typing")
        # At this point, we are sure that this calendar is ours. So we cut the line by the separator of our calendar
        name, action, year, month, day = call.data.split(calendar_2_callback.sep)
        # Processing the calendar. Get either the date or None if the buttons are of a different type
        date = calendar.calendar_query_handler(
            bot=bot, call=call, name=name, action=action, year=year, month=month, day=day
        )

        if action == "DAY":
            bot.send_message(
                chat_id=call.from_user.id,
                text=f"Has elegido {date.strftime('%d-%m-%Y')}",
            )
            # data_holder.insert(2, date.strftime('%Y-%m-%d'))
            tf.temp_data_writer(str(call.from_user.id), date.strftime('%Y-%m-%d'), DATA_DIVIDER)
            # print(f"{calendar_1_callback}: Day: {date.strftime('%d.%m.%Y')}")
            # print(data_holder[0] + ',' + data_holder[1] + ',' + data_holder[2])
            confirmar_markup = types.InlineKeyboardMarkup(row_width=2)
            b_si = types.InlineKeyboardButton("Si!", callback_data="si_f")
            b_no = types.InlineKeyboardButton("No :(", callback_data="no_f")
            b_cancel = types.InlineKeyboardButton("Cambie de opinion, se cancela todo!!", callback_data="p_cancel")
            confirmar_markup.add(b_si, b_no, b_cancel)
            bot.send_message(call.from_user.id, Sol_ver, reply_markup=confirmar_markup)
        elif action == "CANCEL":
            # data_holder.clear()
            tf.temp_file_finish(str(call.from_user.id))
            bot.send_message(
                chat_id=call.from_user.id,
                text="Proceso Cancelado",
                reply_markup=keyboard1
            )
            # print(f"{calendar_1_callback}: Cancellation")

        # d1_y = data_holder[1][0:4]
        # d1_m = data_holder[1][5:7]
        # d1_d = data_holder[1][8:10]
        # d2_y = data_holder[2][0:4]
        # d2_m = data_holder[2][5:7]
        # d2_d = data_holder[2][8:10]
        #
        # print(d1_y)
        # print(d1_m)
        # print(d1_d)
        # print(d2_y)
        # print(d2_m)
        # print(d2_d)
    except Exception as e11:
        bot.send_message(call.from_user.id, Error_gen, reply_markup=keyboard1)
        bot.send_message(CHAT_LOGGER, "Error Generado en " + str(callback_inline.__name__) + " " + str(e11) +
                         "Para usuario ")
        print(e11)


@bot.callback_query_handler(func=lambda call: call.data.startswith("si_f"))
def confirmacion_fechas(call: types.CallbackQuery):
    try:
        bot.send_chat_action(call.from_user.id, "typing")
        bot.delete_message(call.from_user.id, call.message.id)
        bot.send_message(call.from_user.id, "Seleccionó si")
        data_holder = tf.temp_data_get(str(call.from_user.id))
        fecha_inicio = datetime.date(int(data_holder[1][0:4]), int(data_holder[1][5:7]), int(data_holder[1][8:10]))
        fecha_fin = datetime.date(int(data_holder[2][0:4]), int(data_holder[2][5:7]), int(data_holder[2][8:10]))

        if fecha_inicio < fecha_fin:
            confirmar_markup = types.InlineKeyboardMarkup(row_width=2)
            b_si = types.InlineKeyboardButton("Si!", callback_data="si_d")
            b_no = types.InlineKeyboardButton("No :(", callback_data="no_d")
            b_cancel = types.InlineKeyboardButton("Cambie de opinion, se cancela todo!!", callback_data="p_cancel")
            confirmar_markup.add(b_si, b_no, b_cancel)
            delta = np.busday_count(fecha_inicio, fecha_fin)
            tf.temp_data_writer(str(call.from_user.id), str(delta), DATA_DIVIDER)
            bot.send_message(call.from_user.id, Sol_dias_1 + str(delta) + Sol_dias_2, reply_markup=confirmar_markup)
        else:
            msg = bot.send_message(call.from_user.id, Error_date)
            tf.temp_file_finish(str(call.from_user.id))
            solicitarvacaciones_cmd(msg)
    except Exception as e12:
        bot.send_message(call.from_user.id, Error_gen, reply_markup=keyboard1)
        bot.send_message(CHAT_LOGGER, "Error Generado en " + str(confirmacion_fechas.__name__) + " " + str(e12) +
                         "Para usuario ")
        print(e12)


@bot.callback_query_handler(func=lambda call: call.data.startswith("no_f"))
def negacion_fechas(call: types.CallbackQuery):
    try:
        bot.send_chat_action(call.from_user.id, "typing")
        bot.delete_message(call.from_user.id, call.message.id)
        tf.temp_file_finish(str(call.from_user.id))
        msg = bot.send_message(call.from_user.id, "Bien empecemos de nuevo")
        solicitarvacaciones_cmd(msg)
    except Exception as e13:
        bot.send_message(call.from_user.id, Error_gen, reply_markup=keyboard1)
        bot.send_message(CHAT_LOGGER, "Error Generado en " + str(negacion_fechas.__name__) + " " + str(e13) +
                         "Para usuario ")
        print(e13)


@bot.callback_query_handler(func=lambda call: call.data.startswith("si_d"))
def confirmacion_dias(call: types.CallbackQuery):
    try:
        bot.send_chat_action(call.from_user.id, "typing")
        bot.delete_message(call.from_user.id, call.message.id)
        confirmar_markup = types.InlineKeyboardMarkup(row_width=2)
        b_si = types.InlineKeyboardButton("Claro", callback_data="si_pm")
        b_no = types.InlineKeyboardButton("No es necesario", callback_data="no_pm")
        b_cancel = types.InlineKeyboardButton("Cambie de opinion, se cancela todo!!", callback_data="p_cancel")
        confirmar_markup.add(b_si, b_no, b_cancel)
        bot.send_message(call.from_user.id, Sol_Rquest_mot, reply_markup=confirmar_markup)
    except Exception as e15:
        bot.send_message(call.from_user.id, Error_gen, reply_markup=keyboard1)
        bot.send_message(CHAT_LOGGER, "Error Generado en " + str(confirmacion_dias.__name__) + " " + str(e15) +
                         "Para usuario ")
        print(e15)


@bot.callback_query_handler(func=lambda call: call.data.startswith("no_d"))
def negacion_dias(call: types.CallbackQuery):
    try:
        bot.send_chat_action(call.from_user.id, "typing")
        bot.delete_message(call.from_user.id, call.message.id)
        msg = bot.send_message(call.from_user.id, "Bien empecemos de nuevo")
        tf.temp_file_finish(str(call.from_user.id))
        solicitarvacaciones_cmd(msg)
    except Exception as e16:
        bot.send_message(call.from_user.id, Error_gen, reply_markup=keyboard1)
        bot.send_message(CHAT_LOGGER, "Error Generado en " + str(negacion_dias.__name__) + " " + str(e16) +
                         "Para usuario ")
        print(e16)


@bot.callback_query_handler(func=lambda call: call.data.startswith("si_pm"))
def pre_conf_motivo_af(call: types.CallbackQuery):
    try:
        bot.send_chat_action(call.from_user.id, "typing")
        rplymrkup = types.ForceReply()
        msg = bot.send_message(call.from_user.id, Sol_mot, reply_markup=rplymrkup)
        bot.register_next_step_handler(msg, motivo_reg)
    except Exception as e21:
        bot.send_message(call.from_user.id, Error_gen, reply_markup=keyboard1)
        bot.send_message(CHAT_LOGGER, "Error Generado en " + str(pre_conf_motivo_af.__name__) + " " + str(e21) +
                         "Para usuario ")
        print(e21)


@bot.callback_query_handler(func=lambda call: call.data.startswith("no_pm"))
def pre_conf_motivo(call: types.CallbackQuery):
    try:
        tf.temp_data_writer(str(call.from_user.id), "Ninguno", DATA_CONTAINER_END)
        bot.send_chat_action(call.from_user.id, "typing")
        bot.delete_message(call.from_user.id, call.message.id)
        bot.send_message(call.from_user.id, "Sin motivo, entendido")
        data_holder = tf.temp_data_get(call.from_user.id)
        bot.send_message(call.from_user.id, Sol_pre_end + "\nFecha de inicio: " + data_holder[1]
                         + "\nFecha de reincorporación: " + data_holder[2] + "\nRepresentando : " + data_holder[3] +
                         " días de vacaciones\n Por el motivo: " + data_holder[4])
        reg_solicitud(call.from_user.id)
    except Exception as e18:
        bot.send_message(call.from_user.id, Error_gen, reply_markup=keyboard1)
        bot.send_message(CHAT_LOGGER, "Error Generado en " + str(pre_conf_motivo.__name__) + " " + str(e18) +
                         "Para usuario ")
        print(e18)


@bot.callback_query_handler(func=lambda call: call.data.startswith("si_m"))
def confirmacion_motivo(call: types.CallbackQuery):
    try:
        bot.send_chat_action(call.from_user.id, "typing")
        bot.delete_message(call.from_user.id, call.message.id)
        bot.send_message(call.from_user.id, "Seleccionó si")
        data_holder = tf.temp_data_get(call.from_user.id)
        bot.send_message(call.from_user.id, Sol_pre_end + "\nFecha de inicio: " + data_holder[1]
                         + "\nFecha de reincorporación: " + data_holder[2] + "\nRepresentando : " + data_holder[3] +
                         " días de vacaciones\n Por el motivo: " + data_holder[4])
        reg_solicitud(call.from_user.id)
    except Exception as e17:
        bot.send_message(call.from_user.id, Error_gen, reply_markup=keyboard1)
        bot.send_message(CHAT_LOGGER, "Error Generado en " + str(confirmacion_motivo.__name__) + " " + str(e17) +
                         "Para usuario ")
        print(e17)


@bot.callback_query_handler(func=lambda call: call.data.startswith("no_m"))
def negacion_motivo(call: types.CallbackQuery):
    try:
        bot.send_chat_action(call.from_user.id, "typing")
        bot.delete_message(call.from_user.id, call.message.id)
        rplymrkup1 = types.ForceReply()
        tf.temp_last_data_eraser(str(call.from_user.id), DATA_DIVIDER)
        msg = bot.send_message(call.from_user.id, "vale entonces escribe de nuevo el motivo", reply_markup=rplymrkup1)
        bot.register_next_step_handler(msg, motivo_reg)
    except Exception as e17:
        bot.send_message(call.from_user.id, Error_gen, reply_markup=keyboard1)
        bot.send_message(CHAT_LOGGER, "Error Generado en " + str(negacion_motivo.__name__) + " " + str(e17) +
                         "Para usuario ")
        print(e17)


@bot.callback_query_handler(func=lambda call: call.data.startswith("p_cancel"))
def proceso_cancelado(call: types.CallbackQuery):
    try:
        bot.send_chat_action(call.from_user.id, "typing")
        bot.delete_message(call.from_user.id, call.message.id)
        tf.temp_file_finish(str(call.from_user.id))
        msg = bot.send_message(call.from_user.id, "Proceso Cancelado", reply_markup=keyboard1)
        text_received(msg)
    except Exception as e18:
        bot.send_message(call.from_user.id, Error_gen, reply_markup=keyboard1)
        bot.send_message(CHAT_LOGGER, "Error Generado en " + str(proceso_cancelado.__name__) + " " + str(e18) +
                         "Para usuario ")
        print(e18)


@bot.callback_query_handler(func=lambda call: call.data.startswith("si_spc"))
def cancelar_sol(call: types.CallbackQuery):
    try:
        bot.delete_message(call.from_user.id, call.message.id)
        bot.send_chat_action(call.from_user.id, "typing")
        if check_user(str(call.from_user.id)):
            conn8 = pyodbc.connect(
                'Driver={SQL Server};'
                'Server=192.168.223.2;'
                'Database=GLSYS_WatchDog;'
                'UID=GROBERLE;'
                'PWD=Grober1;'
            )
            cursor8 = conn8.cursor()
            query7 = "UPDATE  [GLSYS_WatchDog].dbo.[GLSYS_Vacaciones_tl] SET Status = 'X' WHERE id_solicitud like'" \
                     + str(call.from_user.id) + "%' AND Status = 'P';"
            cursor8.execute(query7)
            cursor8.commit()
            # print(row8)
            cursor8.close()
            conn8.close()
            bot.send_message(call.from_user.id, Sol_c_before_approval, reply_markup=keyboard1)
    except Exception as err:
        bot.send_message(call.from_user.id, Error_gen, reply_markup=keyboard1)
        bot.send_message(CHAT_LOGGER, "Error Generado en " + str(cancelar_sol.__name__) + " " + str(err) +
                         " Para usuario ")
        print(err)


@bot.callback_query_handler(func=lambda call: call.data.startswith("no_spc"))
def cancelar_sol(call: types.CallbackQuery):
    bot.send_chat_action(call.from_user.id, "typing")
    bot.delete_message(call.from_user.id, call.message.id)
    bot.send_message(call.from_user.id, Entendido, reply_markup=keyboard1)
    bot.send_sticker(call.from_user.id, st.s_ok)


# hilos  ##############################################
def receiving_message():
    bot.infinity_polling()


# main #################################################
if __name__ == '__main__':
    print("iniciando bot")
    thread_bot = threading.Thread(name="tlebot_thread", target=receiving_message)
    try:
        query = "SELECT Telegram_chat_id FROM [GLSYS_WatchDog].dbo.[GLSYS_Empleados_telegram] "
        conn = pyodbc.connect(
            'Driver={SQL Server};'
            'Server=192.168.223.2;'
            'Database=GLSYS_WatchDog;'
            'UID=GROBERLE;'
            'PWD=Grober1;'
        )
        cursor = conn.cursor()
        cursor.execute(query)
        data = cursor.fetchall()
        print("ID Reg")
        for row in data:
            reg_users.append(row.Telegram_chat_id)
            print(row.Telegram_chat_id)
        thread_bot.start()
        print("Bot iniciado")
    except Exception as e:
        print(e)
