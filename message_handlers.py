from misc_func import *
import pyodbc
import datetime
import temp_file_handler as tf
import stickers as st
from custom_classes import RequestStatus
from Exception_handler import *


@bot.message_handler(commands=["start"])
def cmd_start(message):
    try:
        query3 = "SELECT Telegram_chat_id, Nombres FROM [GLSYS_WatchDog].dbo.[GLSYS_Empleados_telegram] WHERE " \
                 "Telegram_chat_id = '" + str(message.chat.id) + "';"
        conn3 = pyodbc.connect(FULL_CONNECTION_STR)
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
    except Exception as err:
        exception_handler(str(err), cmd_start.__name__, message.chat.id)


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
        exception_handler(str(err), cmd_reinicio.__name__, message.chat.id)


""""" Con filtro para una solicitud por usario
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
                    bot.send_message(message.chat.id, Error_command)
            else:
                bot.send_sticker(message.chat.id, st.s_nope)
                bot.send_message(message.chat.id, Error_pending, reply_markup=keyboard1)
        else:
            bot.send_message(message.chat.id, usr_denied)
    except Exception as err:
        exception_handler(str(err), solicitarvacaciones_cmd.__name__, message.chat.id)


@bot.message_handler(commands=["consulta_dias"])
def consulta_dias_cmd(message):
    try:
        if check_user(str(message.chat.id)):
            bot.send_message(message.chat.id, Placeholder)
        else:
            bot.send_sticker(message.chat.id, st.s_nope)
            bot.send_message(message.chat.id, usr_denied)
    except Exception as err:
        exception_handler(str(err), consulta_dias_cmd.__name__, message.chat.id)


@bot.message_handler(commands=["solicitudpendiente"])
def solicitudpendiente_cmd(message):
    try:
        if check_user(str(message.chat.id)):
            conn8 = pyodbc.connect(FULL_CONNECTION_STR)
            cursor8 = conn8.cursor()
            query7 = "SELECT id_solicitud, Fecha_solicitud, Fecha_inicio, Fecha_fin, Num_dias, Motivo, Status FROM " \
                     "[GLSYS_WatchDog].dbo.[GLSYS_Vacaciones_tl] WHERE id_solicitud like'" + str(message.chat.id) + \
                     "%' AND Status = '" + RequestStatus.STAT_PENDING_GEN + "' OR Status = '" + \
                     RequestStatus.STAT_APPROVED_RH + "' OR Status = '" + RequestStatus.STAT_APPROVED_RH_CH + \
                     "' OR Status = '" + RequestStatus.STAT_APPROVED_MAN + "' OR Status = '" + \
                     RequestStatus.STAT_APPROVED_MAN_CH + "';"
            cursor8.execute(query7)
            row8 = cursor8.fetchone()
            # print(row8)
            cursor8.close()
            conn8.close()
            if row8:
                status = str(row8.Status)
                status = status.strip()
                if status == RequestStatus.STAT_APPROVED_MAN or status == RequestStatus.STAT_APPROVED_MAN_CH:
                    bot.send_chat_action(message.chat.id, "typing")
                    bot.send_message(message.chat.id, Sol_pending_1 + "\nFecha de Solicitud: " +
                                     str(row8.Fecha_solicitud) + "\nFecha de inicio: " + str(row8.Fecha_inicio)
                                     + "\nFecha de reincoporación: " + str(row8.Fecha_fin) + "\nTotal de días: "
                                     + str(row8.Num_dias) + "\nPor el motivo: " + str(row8.Motivo) + "\n"
                                     + Sol_notify_accepted_sup + str(row8.Fecha_solicitud) + Sol_notify_accepted_sup_1)
                    confirmar_markup = types.InlineKeyboardMarkup(row_width=2)
                    b_si = types.InlineKeyboardButton("Si!", callback_data="si_spc:" + status + ";"
                                                                           + str(row8.id_solicitud))
                    b_no = types.InlineKeyboardButton("No, Solo quería revisar", callback_data="no_spc")
                    confirmar_markup.add(b_si, b_no)
                    bot.send_message(message.chat.id, "¿Quieres Cancelarla?", reply_markup=confirmar_markup)
                if status == RequestStatus.STAT_APPROVED_RH or status == RequestStatus.STAT_APPROVED_RH:
                    bot.send_chat_action(message.chat.id, "typing")
                    bot.send_message(message.chat.id, Sol_pending_1 + "\nFecha de Solicitud: " +
                                     str(row8.Fecha_solicitud) + "\nFecha de inicio: " + str(row8.Fecha_inicio)
                                     + "\nFecha de reincoporación: " + str(row8.Fecha_fin) + "\nTotal de días: "
                                     + str(row8.Num_dias) + "\nPor el motivo: " + str(row8.Motivo) + "\n"
                                     + Sol_notify_accepted_rh + str(row8.Fecha_solicitud) + Sol_notify_accepted_rh_1)
                    confirmar_markup = types.InlineKeyboardMarkup(row_width=2)
                    b_si = types.InlineKeyboardButton("Si!", callback_data="si_spc:" + status + ";"
                                                                           + str(row8.id_solicitud))
                    b_no = types.InlineKeyboardButton("No, Solo quería revisar", callback_data="no_spc")
                    confirmar_markup.add(b_si, b_no)
                    bot.send_message(message.chat.id, "¿Quieres Cancelarla?", reply_markup=confirmar_markup)
                if status == RequestStatus.STAT_PENDING_GEN:
                    bot.send_chat_action(message.chat.id, "typing")
                    bot.send_message(message.chat.id, Sol_pending_1 + "\nFecha de Solicitud: " +
                                     str(row8.Fecha_solicitud) + "\nFecha de inicio: " + str(row8.Fecha_inicio)
                                     + "\nFecha de reincoporación: " + str(row8.Fecha_fin) + "\nTotal de días: "
                                     + str(row8.Num_dias) + "\nPor el motivo: " + str(row8.Motivo) + "\n"
                                     + Sol_pending_2)
                    confirmar_markup = types.InlineKeyboardMarkup(row_width=2)
                    b_si = types.InlineKeyboardButton("Si!", callback_data="si_spc:" + status + ";"
                                                                           + str(row8.id_solicitud))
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
    except Exception as err:
        exception_handler(str(err), solicitudpendiente_cmd.__name__, message.chat.id)


@bot.message_handler(commands=["adminsolicitudes"])
def adminsolicitudes_cmd(message):
    try:
        if check_user(str(message.chat.id)):
            conn_sol = pyodbc.connect(FULL_CONNECTION_STR)
            cursor_sol = conn_sol.cursor()
            query_sol = "SELECT TOP 10 id_solicitud, FORMAT(Fecha_solicitud, 'dd/MM/yyyy') as Fecha_solicitud," \
                        "FORMAT(Fecha_inicio,'dd/MM/yyyy') as Fecha_inicio , FORMAT(Fecha_fin,'dd/MM/yyyy') as " \
                        "Fecha_fin, Motivo FROM [GLSYS_WatchDog].dbo.[GLSYS_Vacaciones_tl] WHERE id_solicitud like'" \
                        + str(message.chat.id) + "%' ORDER BY Fecha_solicitud DESC"
            # print(query_sol)
            keyboard_sol = types.InlineKeyboardMarkup(row_width=1)
            cursor_sol.execute(query_sol)
            data = cursor_sol.fetchall()
            if data:
                for row in data:
                    b_sol = types.InlineKeyboardButton("Solicitud levantada: " + str(row.Fecha_solicitud) + " para ->" +
                                                       str(row.Fecha_inicio) + "-" + str(row.Fecha_fin),
                                                       callback_data="Sol:" + str(row.id_solicitud))
                    keyboard_sol.add(b_sol)
                bot_cancel = types.InlineKeyboardButton("Cambie de opinion, se cancela todo!!",
                                                        callback_data="p_cancel")
                keyboard_sol.add(bot_cancel)
                bot.send_chat_action(message.chat.id, 'choose_sticker')
                bot.send_sticker(message.chat.id, st.s_nice)
                bot.send_chat_action(message.chat.id, 'typing')
                bot.send_message(message.chat.id, Admin_sol_bienv, reply_markup=keyboard_sol)
                cursor_sol.close()
                conn_sol.close()
            else:
                bot.send_chat_action(message.chat.id, 'choose_sticker')
                bot.send_sticker(message.chat.id, st.s_oops)
                bot.send_chat_action(message.chat.id, 'typing')
                bot.send_message(message.chat.id, Admin_sol_bienv_err, reply_markup=keyboard1)

        else:
            bot.send_sticker(message.chat.id, st.s_nope)
            bot.send_message(message.chat.id, usr_denied)
    except Exception as err:
        exception_handler(str(err), adminsolicitudes_cmd.__name__, message.chat.id)


@bot.message_handler(commands=["comentario"])
def comentario_cmd(message):
    try:
        if check_user(str(message.chat.id)):
            bot.send_chat_action(message.chat.id, "typing")
            bot.send_sticker(message.chat.id, st.s_wow)
            rplymrkp = types.ForceReply()
            msg = bot.send_message(message.chat.id, Comentario_start, reply_markup=rplymrkp)
            bot.register_next_step_handler(msg, send_comment)
        else:
            bot.send_sticker(message.chat.id, st.s_nope)
            bot.send_message(message.chat.id, usr_denied)
    except Exception as err:
        exception_handler(str(err), comentario_cmd.__name__, message.chat.id)


@bot.message_handler(commands=["hola"])
def hola_egg(message):
    try:
        bot.send_chat_action(message.chat.id, "record_voice")
        bot.send_sticker(message.chat.id, st.s_egg_hi)
        bot.send_audio(chat_id=message.chat.id, audio=open("./Resources/Hola.mp3", "rb"), caption="Hola")
    except Exception as err:
        exception_handler(str(err), hola_egg.__name__, message.chat.id)


@bot.message_handler(commands=["responder"])
def solicitudes_cmd(message):
    try:
        keyboard_sol = types.InlineKeyboardMarkup(row_width=1)
        if not check_user(str(message.chat.id)):
            bot.send_sticker(message.chat.id, st.s_nope)
            bot.send_message(message.chat.id, usr_denied)
            return False
        if message.chat.id == RH_ID:
            data = get_pending_requests()
            if not data == 1:
                for row in data:
                    b_sol = types.InlineKeyboardButton("Solicitud de: " + str(row.Nombre_full) + " del día:  " +
                                                       str(row.Fecha_solicitud), callback_data="Res_sol:rh;"
                                                                                               + str(row.id_solicitud)
                                                                                               + ";"
                                                                                               + str(message.chat.id))
                    keyboard_sol.add(b_sol)
                bot_cancel = types.InlineKeyboardButton("Cambie de opinion, se cancela todo!!",
                                                        callback_data="p_cancel")
                keyboard_sol.add(bot_cancel)
                bot.send_message(message.chat.id, Admin_sol_bplus, reply_markup=keyboard_sol)
            else:
                bot.send_message(message.chat.id, Admin_sol_bperr)
        else:
            data = get_pending_requests(message.chat.id)
            if not data == 1 or data == -1:
                for row in data:
                    b_sol = types.InlineKeyboardButton("Solicitud de: " + str(row.Nombre_full) + " del día:  " +
                                                       str(row.Fecha_solicitud), callback_data="Res_sol:sup;"
                                                                                               + str(row.id_solicitud)
                                                                                               + ";"
                                                                                               + str(message.chat.id))
                    keyboard_sol.add(b_sol)
                bot_cancel = types.InlineKeyboardButton("Cambie de opinion, se cancela todo!!",
                                                        callback_data="p_cancel")
                keyboard_sol.add(bot_cancel)
                bot.send_message(message.chat.id, Admin_sol_bplus, reply_markup=keyboard_sol)
            else:
                bot.send_message(message.chat.id, Admin_sol_bperr)
    except Exception as err:
        exception_handler(str(err), solicitudes_cmd.__name__, message.chat.id)


@bot.message_handler(commands=["anuncio"])
def anuncio_cmd(message):
    try:
        if not check_user(str(message.chat.id)):
            bot.send_sticker(message.chat.id, st.s_nope)
            bot.send_message(message.chat.id, usr_denied + "Not_reg")
            return False
        if not chk_is_admin(message.chat.id):
            bot.send_sticker(message.chat.id, st.s_nope)
            bot.send_message(message.chat.id, usr_denied + "Not_admin")
            return False
        mrkp = types.ForceReply()
        bot.send_message(message.chat.id, An_welcome, reply_markup=mrkp)
        bot.register_next_step_handler(message, store_msg)
    except Exception as err:
        exception_handler(str(err), anuncio_cmd.__name__, message.chat.id)


@bot.message_handler(commands=["admin"])
def admin_cmd(message):
    try:
        if not check_user(str(message.chat.id)):
            bot.send_sticker(message.chat.id, st.s_nope)
            bot.send_message(message.chat.id, usr_denied + "Not_reg")
            return False
        if not chk_is_admin(message.chat.id):
            bot.send_sticker(message.chat.id, st.s_nope)
            bot.send_message(message.chat.id, usr_denied + "Not_admin")
            return False
        if message.chat.id == RH_ID:
            bot.send_message(message.chat.id, Admin_checkout, reply_markup=markup)
            keyboard_admin = types.ReplyKeyboardMarkup(row_width=2, resize_keyboard=True)
            button1 = types.KeyboardButton(text='/vacacionesotro')
            button2 = types.KeyboardButton(text='/responder')
            button3 = types.KeyboardButton(text='/anuncio')
            button4 = types.KeyboardButton(text='/regresar_principal')
            keyboard_admin.add(button1, button2, button3, button4)
            bot.send_message(message.chat.id, Admin_menu_welcome_rh, reply_markup=keyboard_admin)
        elif message.chat.id == ADMIN_ID:
            bot.send_message(message.chat.id, Admin_checkout, reply_markup=markup)
            keyboard_admin = types.ReplyKeyboardMarkup(row_width=2, resize_keyboard=True)
            button1 = types.KeyboardButton(text='/vacacionesotro')
            button2 = types.KeyboardButton(text='/responder')
            button3 = types.KeyboardButton(text='/anuncio')
            button4 = types.KeyboardButton(text='/regresar_principal')
            button5 = types.KeyboardButton(text='/sleep')
            button6 = types.KeyboardButton(text='/takedown')
            keyboard_admin.add(button1, button2, button3, button4, button6, button5)
            bot.send_message(message.chat.id, Admin_menu_welcome_superuser, reply_markup=keyboard_admin)
        else:
            bot.send_message(message.chat.id, Admin_checkout, reply_markup=markup)
            keyboard_admin = types.ReplyKeyboardMarkup(row_width=2, resize_keyboard=True)
            button4 = types.KeyboardButton(text='/regresar_principal')
            button1 = types.KeyboardButton(text='/vacacionesotro')
            button2 = types.KeyboardButton(text='/responder')
            keyboard_admin.add(button1, button2, button4)
            bot.send_message(message.chat.id, Admin_menu_welcome_sup, reply_markup=keyboard_admin)
    except Exception as err:
        exception_handler(str(err), text_received.__name__, message.chat.id)


@bot.message_handler(commands=["vacacionesotro"])
def vacaciones_otro_cmd(message):
    try:
        if not check_user(str(message.chat.id)):
            bot.send_sticker(message.chat.id, st.s_nope)
            bot.send_message(message.chat.id, usr_denied + "Not_reg")
            return False
        if not chk_is_admin(message.chat.id):
            bot.send_sticker(message.chat.id, st.s_nope)
            bot.send_message(message.chat.id, usr_denied + "Not_admin")
            return False
        confirmar = types.InlineKeyboardMarkup(row_width=2)
        button_si = types.InlineKeyboardButton(text="Si :D", callback_data="si_o_name:")
        button_no = types.InlineKeyboardButton(text="Nope :/", callback_data="no_o_name:")
        button_cancel = types.InlineKeyboardButton(text="Cambie de opinion, se cancela todo!!",
                                                   callback_data="p_cancel")
        confirmar.add(button_no, button_si, button_cancel)
        bot.send_message(message.chat.id, Sol_o_req_id_emp, reply_markup=confirmar)
    except Exception as err:
        exception_handler(str(err), vacaciones_otro_cmd.__name__, message.chat.id)


@bot.message_handler(content_types=["text"])
def text_received(message):
    try:
        if not message.text.startswith('/'):
            query4 = "SELECT Telegram_chat_id, Nombres FROM [GLSYS_WatchDog].dbo.[GLSYS_Empleados_telegram] WHERE " \
                     "Telegram_chat_id = '" + str(message.chat.id) + "';"
            conn4 = pyodbc.connect(FULL_CONNECTION_STR)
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
            cursor4.close()
            conn4.close()
    except Exception as err:
        exception_handler(str(err), text_received.__name__, message.chat.id)


@bot.message_handler(content_types=["contact"])
def contact_received(message):
    try:
        bot.send_chat_action(message.chat.id, "typing")
        reg_contact(message)
    except Exception as err:
        exception_handler(str(err), contact_received.__name__, message.chat.id)
