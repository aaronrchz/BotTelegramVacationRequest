from Flavour_Text import *
from bot_setup import *
from telebot import types
import pyodbc
import datetime
import temp_file_handler as tf
import stickers as st
from custom_classes import RequestStatus
import re
import unidecode


def chk_is_admin(id_telegram):
    if not id_telegram == ADMIN_ID or id_telegram == RH_ID:
        query_get_telegram_id = "SELECT sup.id_supervisor FROM [GLSYS_WatchDog].dbo." \
                                "[GLSYS_Supervisores_tl] AS sup " \
                                "INNER JOIN [GLSYS_WatchDog].dbo.[GLSYS_Empleados_telegram] AS tel " \
                                "ON sup.id_supervisor = tel.id_empleado WHERE tel.Telegram_chat_id = '" + \
                                str(id_telegram) + "';"
        conn_query = pyodbc.connect(FULL_CONNECTION_STR)
        cursor_query = conn_query.cursor()
        cursor_query.execute(query_get_telegram_id)
        data = cursor_query.fetchone()
        if data:
            return True
        else:
            return False
    else:
        return True


def query_get_admin_id(id_telegram):
    query_get_telegram_id = "SELECT sup.id_supervisor FROM [GLSYS_WatchDog].dbo." \
                            "[GLSYS_Supervisores_tl] AS sup " \
                            "INNER JOIN [GLSYS_WatchDog].dbo.[GLSYS_Empleados_telegram] AS tel " \
                            "ON sup.id_supervisor = tel.id_empleado WHERE tel.Telegram_chat_id = '" + str(id_telegram) \
                            + "';"
    conn_query = pyodbc.connect(FULL_CONNECTION_STR)
    cursor_query = conn_query.cursor()
    cursor_query.execute(query_get_telegram_id)
    data = cursor_query.fetchone()
    if data:
        return int(data.id_supervisor)
    else:
        return 1


def get_pending_requests(id_admin=0):
    conn_req = pyodbc.connect(FULL_CONNECTION_STR)
    cursor_req = conn_req.cursor()
    if id_admin == 0:
        query_req_pending = "SELECT v.id_solicitud, v.Fecha_solicitud, v.Fecha_inicio, v.Fecha_fin, " \
                            "CONCAT(e.Nombres, ' ', e.ApellidoP) as Nombre_full, e.Telegram_chat_id, e.Id_empleado" \
                            " FROM  [GLSYS_WatchDog].dbo.[GLSYS_Vacaciones_tl] as v " \
                            "INNER JOIN [GLSYS_WatchDog].dbo.[GLSYS_Empleados_telegram] AS e ON e.id_empleado = " \
                            "v.id_empleado  WHERE v.Status = '" \
                            + RequestStatus.STAT_PENDING_GEN + "' OR v.Status = '" + RequestStatus.STAT_APPROVED_RH + \
                            "' OR v.Status = '" + RequestStatus.STAT_APPROVED_RH_CH + "' OR v.Status = '" + \
                            RequestStatus.STAT_APPROVED_MAN + "' OR v.Status = '" + \
                            RequestStatus.STAT_APPROVED_MAN_CH + "';"
        cursor_req.execute(query_req_pending)
        data = cursor_req.fetchall()
        if data:
            return data
        else:
            return 1
    else:
        user = query_get_admin_id(id_admin)
        if not user == 1:
            query_req_pending = "SELECT j.id_solicitud, j.Fecha_solicitud,  j.Fecha_inicio, j.Fecha_fin, " \
                                "CONCAT(i.Nombres, ' ', " \
                                "i.ApellidoP) as Nombre_full FROM [GLSYS_WatchDog].dbo.[GLSYS_Vacaciones_tl]  as j" \
                                " INNER JOIN [GLSYS_WatchDog].dbo.[GLSYS_Empleados_telegram] AS i ON j.id_empleado = " \
                                "i.id_empleado INNER JOIN [GLSYS_WatchDog].dbo.[GLSYS_Supervisores_tl] AS  s  " \
                                "ON i.Encargado = s.id_supervisor WHERE i.Encargado = " + str(user) + \
                                " AND (j.Status = '" + RequestStatus.STAT_PENDING_GEN + "' OR j.Status = '" + \
                                RequestStatus.STAT_APPROVED_RH + "' OR j.Status = '" + \
                                RequestStatus.STAT_APPROVED_RH_CH + "' OR j.Status = '" + \
                                RequestStatus.STAT_APPROVED_MAN + "' OR j.Status = '" + \
                                RequestStatus.STAT_APPROVED_MAN_CH + "');"
            print(query_req_pending)
            cursor_req.execute(query_req_pending)
            data = cursor_req.fetchall()
            if data:
                return data
            else:
                return 1


def notify_sup_so(sol_id, id_sup, nom_emp, id_emp_tel):
    query4 = "SELECT Telegram_chat_id, Nombres FROM [GLSYS_WatchDog].dbo.[GLSYS_Empleados_telegram] WHERE " \
             "id_empleado = '" + str(id_sup) + "';"
    conn4 = pyodbc.connect(FULL_CONNECTION_STR)
    cursor4 = conn4.cursor()
    cursor4.execute(query4)
    row3 = cursor4.fetchone()
    chat_sup = int(row3.Telegram_chat_id)
    bot.send_sticker(chat_sup, st.s_hello)
    confirmar_markup = types.InlineKeyboardMarkup(row_width=2)
    b_si = types.InlineKeyboardButton("Si,¡de una!", callback_data="Res_sol:sup;" + str(sol_id) + ";" + str(id_emp_tel))
    b_no = types.InlineKeyboardButton("Nah, lo haré después :p", callback_data="res_snooze_sol")
    confirmar_markup.add(b_si, b_no)
    bot.send_message(chat_sup, Notify_sup_sol_t0 + row3.Nombres + Notify_sup_sol_t1 + str(sol_id) +
                     Notify_connector_gen + str(nom_emp))
    bot.send_message(chat_sup, Notify_sup_sol_t2, reply_markup=confirmar_markup)
    cursor4.close()
    conn4.close()


def notify_rh_so(sol_id, nom_emp, id_emp_tel):
    bot.send_sticker(RH_ID, st.s_hello)
    confirmar_markup = types.InlineKeyboardMarkup(row_width=2)
    b_si = types.InlineKeyboardButton("Si,¡de una!", callback_data="Res_sol:rh;"+str(sol_id) + ";" + str(id_emp_tel))
    b_no = types.InlineKeyboardButton("Nah, lo haré después :p", callback_data="res_snooze_sol")
    confirmar_markup.add(b_si, b_no)
    bot.send_message(RH_ID, Notify_rh_sol_t1 + str(sol_id) + Notify_connector_gen + str(nom_emp))
    bot.send_message(RH_ID, Notify_rh_sol_t2, reply_markup=confirmar_markup)


def work_in_progress_callback(message_id, user_id):
    bot.delete_message(user_id, message_id)
    bot.send_sticker(user_id, st.s_progress_ghost)
    bot.send_message(user_id, WorkInProgress)


def send_comment(message):
    try:
        queryc = "SELECT Telegram_chat_id, Nombres, ApellidoP, ApellidoM FROM [GLSYS_WatchDog].dbo." \
                "[GLSYS_Empleados_telegram] WHERE Telegram_chat_id = '" + str(message.chat.id) + "'"
        now = datetime.datetime.now()
        conn = pyodbc.connect(FULL_CONNECTION_STR)
        cursor = conn.cursor()
        cursor.execute(queryc)
        data = cursor.fetchone()
        nombre_c = data.Nombres + " " + data.ApellidoP + " " + data.ApellidoM
        bot.send_sticker(CHAT_LOGGER, st.s_egg_huh)
        bot.send_message(CHAT_LOGGER, "Nuevo comentario de " + str(message.chat.id) + " " + nombre_c + " \n en: "
                         + str(now) + "\n" + message.text)
        bot.send_sticker(message.chat.id, st.s_dev_working)
        bot.send_chat_action(message.chat.id, 'typing')
        bot.send_message(message.chat.id, Comentario_end, reply_markup=keyboard1)
    except Exception as err:
        bot.send_message(message.chat.id, Error_gen, reply_markup=keyboard1)
        bot.send_message(CHAT_LOGGER, "Error Generado en " + str(send_comment.__name__) + " " + str(err) +
                         "Para usuario ")
        print(err)


def reg_dias(message):
    try:
        if message.text.isdigit():
            confirmar_markup = types.InlineKeyboardMarkup(row_width=2)
            b_si = types.InlineKeyboardButton("Si!", callback_data="si_d")
            b_no = types.InlineKeyboardButton("No :(", callback_data="no_d")
            b_cancel = types.InlineKeyboardButton("Cambie de opinion, se cancela todo!!", callback_data="p_cancel")
            confirmar_markup.add(b_si, b_no, b_cancel)
            tf.temp_data_writer(str(message.from_user.id), str(message.text), DATA_DIVIDER)
            bot.send_message(message.chat.id, Sol_dias_1 + str(message.text) + Sol_dias_2, reply_markup=confirmar_markup
                             )
        else:
            rplymrkup = types.ForceReply()
            msg = bot.send_message(message.chat.id, Error_sol_dias, reply_markup=rplymrkup
                                   )
            bot.register_next_step_handler(msg, reg_dias)

    except Exception as err:
        bot.send_message(message.chat.id, Error_gen, reply_markup=keyboard1)
        bot.send_message(CHAT_LOGGER, "Error Generado en " + str(reg_dias.__name__) + " " + str(err) +
                         "Para usuario ")
        print(err)


def check_pending(id_usr):
    try:
        conn7 = pyodbc.connect(FULL_CONNECTION_STR)
        cursor7 = conn7.cursor()
        query7 = "SELECT id_solicitud FROM [GLSYS_WatchDog].dbo.[GLSYS_Vacaciones_tl] WHERE id_solicitud like'"\
                 + str(id_usr) + "%' AND Status = 'P';"
        cursor7.execute(query7)
        row7 = cursor7.fetchall()
        cursor7.close()
        conn7.close()
        count = 0
        if row7:
            for item in row7:
                count = count + 1
            if count >= 3:
                return True
            else:
                return False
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
        conn1 = pyodbc.connect(FULL_CONNECTION_STR)
        cursor1 = conn1.cursor()
        if len(data_container[0]) > 4:
            query1 = "SELECT id_empleado, Nombres, ApellidoP, ApellidoM, Encargado FROM [GLSYS_WatchDog].dbo." \
                     "[GLSYS_Empleados_telegram] WHERE Telegram_chat_id = " \
                "'" + str(id_usr) + "';"
        else:
            query1 = "SELECT id_empleado, Nombres, ApellidoP, ApellidoM, Encargado FROM [GLSYS_WatchDog].dbo." \
                     "[GLSYS_Empleados_telegram] WHERE id_empleado = " \
                     "'" + str(data_container[0]) + "';"
        cursor1.execute(query1)
        emp_id = cursor1.fetchone()
        nom_emp = str(emp_id.Nombres) + " " + str(emp_id.ApellidoP) + " " + str(emp_id.ApellidoM)
        encargado = str(emp_id.Encargado)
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
        notify_rh_so(id_sol, nom_emp, id_usr)
        notify_sup_so(id_sol, encargado, nom_emp, id_usr)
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
    conn2 = pyodbc.connect(FULL_CONNECTION_STR)
    cursor2 = conn2.cursor()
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
        conn2 = pyodbc.connect(FULL_CONNECTION_STR)
        cursor2 = conn2.cursor()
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


def get_emp_data(message):
    if message.text.isdigit():
        if not tf.temp_file_exist(str(message.chat.id)):
            conn_query = pyodbc.connect(FULL_CONNECTION_STR)
            cursor_emp = conn_query.cursor()
            query = "SELECT CONCAT(Nombres, ' ', ApellidoP) as [Name], Id_empleado FROM [GLSYS_WatchDog].dbo." \
                    "[GLSYS_Empleados_telegram] WHERE id_empleado = " + message.text + ";"
            print(query)
            cursor_emp.execute(query)
            data = cursor_emp.fetchone()
            if not data:
                mrkp = types.InlineKeyboardMarkup(row_width=1)
                b = types.InlineKeyboardButton("Si :/", callback_data="retry_data_search")
                b_c = types.InlineKeyboardButton("No :P", callback_data="p_cancel")
                mrkp.add(b, b_c)
                bot.send_chat_action(message.chat.id, "typing")
                bot.send_message(message.chat.id, Sol_o_req_no_emp_f, reply_markup=mrkp)
                return False
            bot.send_chat_action(message.chat.id, "typing")
            bot.send_message(message.chat.id, data.Name)
            bot.send_chat_action(message.chat.id, "typing")
            bot.send_message(message.chat.id, Sol_inicio, reply_markup=markup)
            tf.temp_data_setup(message.text, message.chat.id)
            register_temp_id(str(message.chat.id), str(data.Id_empleado))
            now = datetime.datetime.now()
            bot.send_message(
                message.chat.id,
                "Elige una Fecha",
                reply_markup=calendar.create_calendar(
                    name=calendar_1_callback.prefix,
                    year=now.year,
                    month=now.month,
                ),
            )
    else:
        rplymrk = types.ForceReply()
        msg = bot.send_message(message.chat.id, "no_num", reply_markup=rplymrk)
        bot.register_next_step_handler(msg, get_emp_data)
    print(message.chat.id)


def data_lookup(message):
    mrkp = types.InlineKeyboardMarkup(row_width=1)
    conn_query = pyodbc.connect(FULL_CONNECTION_STR)
    cursor_query = conn_query.cursor()
    names = char_makeup(str(message.text))
    query_get = "SELECT Id_empleado, CONCAT(Nombres, ' ', ApellidoP) as [Name] FROM [GLSYS_WatchDog].dbo." \
                "[GLSYS_Empleados_telegram] WHERE Nombres LIKE '%" + names + "%' OR  ApellidoP LIKE '%" + \
                names + "%' OR ApellidoM LIKE '%" + names + "%'"
    print(query_get)
    cursor_query.execute(query_get)
    data = cursor_query.fetchall()
    if data:
        for item in data:
            b = types.InlineKeyboardButton(item.Name, callback_data="sol_o_id_emp:" + str(item.Id_empleado))
            mrkp.add(b)
        b = types.InlineKeyboardButton("No es ninguno", callback_data="retry_id_search")
        b_c = types.InlineKeyboardButton("Cambié de opinion, se cancela todo !!!!", callback_data="p_cancel")
        mrkp.add(b, b_c)
        bot.send_message(message.chat.id, Sol_o_req_emp_f, reply_markup=mrkp)
    else:
        b = types.InlineKeyboardButton("Si :/", callback_data="retry_id_search")
        b_c = types.InlineKeyboardButton("No :P", callback_data="p_cancel")
        mrkp.add(b, b_c)
        bot.send_message(message.chat.id, Sol_o_req_no_emp_f, reply_markup=mrkp)


def char_makeup(data):
    new_data = re.sub('([A-Z]{1})', r'\1', data[0]).upper()
    new_data = new_data + re.sub('([A-Z]{1})', r'\1', data[1: len(data)]).lower()
    new_data = unidecode.unidecode(new_data)
    return new_data


def send_all(message_id, w_photo=False):
    file = open("./tempdata/" + str(message_id) + ".txt", "r")
    data = str(file.read())
    file.close()
    data.replace("msg_p_photo:", "")
    data_holder = data.split(DATA_DIVIDER)
    data = data_holder[0]
    now = datetime.datetime.now()
    name = get_emp_name(str(message_id))
    for item in reg_users:
        bot.send_message(item, An_Flavour_1 + name + An_Flavour_2 + str(now) + An_Flavour_3 + data)
        if w_photo:
            photo_id = data_holder[1]
            photo_caption = data_holder[2]
            bot.send_photo(item, photo_id, photo_caption)
    tf.temp_file_finish(message_id)


def store_msg(message):
    mrkp = types.InlineKeyboardMarkup(row_width=2)
    tf.temp_file_message(str(message.chat.id), message.text)
    b_no = types.InlineKeyboardButton("¡nah!", callback_data="msg_diff:")
    b_si = types.InlineKeyboardButton("¡Si!", callback_data="msg_p_photo:")
    b_cancel = types.InlineKeyboardButton("¡Cambie de opinion, se cancela todo!", callback_data="p_cancel")
    mrkp.add(b_si, b_no, b_cancel)
    bot.send_message(message.chat.id, An_add_p, reply_markup=mrkp)


def get_photo_id(message):
    photo_data = message.photo
    if message.caption is None:
        caption = "Imagen Adjunta"
    else:
        caption = str(message.caption)
    if photo_data is not None:
        mrkp = types.InlineKeyboardMarkup(row_width=2)
        b_1 = types.InlineKeyboardButton("Si", callback_data="p_data:")
        tf.temp_data_writer(str(message.chat.id), str(message.photo[-1].file_id), DATA_DIVIDER)
        tf.temp_data_writer(str(message.chat.id), caption, DATA_DIVIDER)
        b_2 = types.InlineKeyboardButton("No", callback_data="p_retry:")
        b_cancel = types.InlineKeyboardButton("Cancelar", callback_data="p_cancel")
        mrkp.add(b_1, b_2, b_cancel)
        bot.send_message(message.chat.id, An_ph_got, reply_markup=mrkp)
    else:
        msg = bot.send_message(message.chat.id, An_err_ph)
        bot.register_next_step_handler(msg, get_photo_id)


def get_emp_name(id_emp):
    conn_query = pyodbc.connect(FULL_CONNECTION_STR)
    cursor_emp = conn_query.cursor()
    query = "SELECT CONCAT(Nombres, ' ', ApellidoP) as [Name] FROM [GLSYS_WatchDog].dbo." \
            "[GLSYS_Empleados_telegram] WHERE  Telegram_chat_id = '" + id_emp + "';"
    print(query)
    cursor_emp.execute(query)
    data = cursor_emp.fetchone()
    if data:
        return str(data.Name)
    else:
        return "Jane John Doe"


def register_temp_id(id_chat, id_emp):
    try:
        query_es = "INSERT INTO [GLSYS_WatchDog].dbo.[GLSYS_Temp_chats] VALUES (" + id_emp + ",'" + id_chat + "')"
        print(query_es)
        conn_es = pyodbc.connect(FULL_CONNECTION_STR)
        cursor_es = conn_es.cursor()
        cursor_es.execute(query_es)
        cursor_es.commit()
    except Exception as err:
        print(err)
        query_es = "UPDATE [GLSYS_WatchDog].dbo.[GLSYS_Temp_chats] SET Temp_chat_id = '" + id_chat + "' WHERE Id_emp " \
                                                                                                     "= " + id_emp + ";"
        print(query_es)
        conn_es = pyodbc.connect(FULL_CONNECTION_STR)
        cursor_es = conn_es.cursor()
        cursor_es.execute(query_es)
        cursor_es.commit()


def get_temp_chat(id_emp):
    query = "SELECT Temp_chat_id from [GLSYS_WatchDog].dbo.[GLSYS_Temp_chats] WHERE id_emp = " + id_emp + ";"
    conn_get = pyodbc.connect(FULL_CONNECTION_STR)
    cursor_get = conn_get.cursor()
    cursor_get.execute(query)
    data = cursor_get.fetchone()
    if data:
        return str(data.Temp_chat_id)
    else:
        return str(CHAT_LOGGER)
