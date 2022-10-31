# callback_handlers.py ##################################
# manejadores  de los callbacks dados al bot en los comandos del chat, además de los procesos subsecuentes en los cuales
# se incluyen dos o más callbacks
from message_handlers import *
from custom_classes import RequestStatus
import pyodbc
import datetime
import temp_file_handler as tf
import stickers as st
from Exception_handler import *


@bot.callback_query_handler(func=lambda call: call.data.startswith(calendar_1_callback.prefix))
def callback_inline(call: types.CallbackQuery):
    try:
        bot.send_chat_action(call.from_user.id, "typing")
        now = datetime.datetime.now()
        name, action, year, month, day = call.data.split(calendar_1_callback.sep)
        date = calendar.calendar_query_handler(
            bot=bot, call=call, name=name, action=action, year=year, month=month, day=day
        )

        if action == "DAY":
            bot.send_message(
                chat_id=call.from_user.id,
                text=f"Has elegido {date.strftime('%d-%m-%Y')}",
            )
            tf.temp_data_writer(str(call.from_user.id), date.strftime('%Y-%m-%d'), DATA_DIVIDER)
            bot.send_message(call.from_user.id, Sol_seg)
            bot.send_message(
                call.from_user.id,
                "Elige una Fecha",
                reply_markup=calendar.create_calendar(
                    name=calendar_2_callback.prefix,
                    year=now.year,
                    month=now.month,
                ),
            )
        elif action == "CANCEL":
            # data_holder.clear()
            tf.temp_file_finish(str(call.from_user.id))
            bot.send_message(
                chat_id=call.from_user.id,
                text="Proceso Cancelado",
                reply_markup=keyboard1
            )
    except Exception as err:
        exception_handler(str(err), callback_inline.__name__, call.from_user.id)


@bot.callback_query_handler(func=lambda call: call.data.startswith(calendar_2_callback.prefix))
def callback_inline(call: types.CallbackQuery):
    try:
        bot.send_chat_action(call.from_user.id, "typing")
        name, action, year, month, day = call.data.split(calendar_2_callback.sep)
        date = calendar.calendar_query_handler(
            bot=bot, call=call, name=name, action=action, year=year, month=month, day=day
        )

        if action == "DAY":
            bot.send_message(
                chat_id=call.from_user.id,
                text=f"Has elegido {date.strftime('%d-%m-%Y')}",
            )
            tf.temp_data_writer(str(call.from_user.id), date.strftime('%Y-%m-%d'), DATA_DIVIDER)
            confirmar_markup = types.InlineKeyboardMarkup(row_width=2)
            b_si = types.InlineKeyboardButton("Si!", callback_data="si_f")
            b_no = types.InlineKeyboardButton("No :(", callback_data="no_f")
            b_cancel = types.InlineKeyboardButton("Cambie de opinion, se cancela todo!!", callback_data="p_cancel")
            confirmar_markup.add(b_si, b_no, b_cancel)
            bot.send_message(call.from_user.id, Sol_ver, reply_markup=confirmar_markup)
        elif action == "CANCEL":
            tf.temp_file_finish(str(call.from_user.id))
            bot.send_message(
                chat_id=call.from_user.id,
                text="Proceso Cancelado",
                reply_markup=keyboard1
            )
    except Exception as err:
        exception_handler(str(err), callback_inline.__name__, call.from_user.id)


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
            bot.send_chat_action(call.from_user.id, "typing")
            rplymrkup = types.ForceReply()
            msg = bot.send_message(call.from_user.id, Sol_dias_pre, reply_markup=rplymrkup)
            bot.register_next_step_handler(msg, reg_dias)
        else:
            msg = bot.send_message(call.from_user.id, Error_date)
            tf.temp_file_finish(str(call.from_user.id))
            solicitarvacaciones_cmd(msg)
    except Exception as err:
        exception_handler(str(err), confirmacion_fechas.__name__, call.from_user.id)


@bot.callback_query_handler(func=lambda call: call.data.startswith("no_f"))
def negacion_fechas(call: types.CallbackQuery):
    try:
        bot.send_chat_action(call.from_user.id, "typing")
        bot.delete_message(call.from_user.id, call.message.id)
        tf.temp_file_finish(str(call.from_user.id))
        msg = bot.send_message(call.from_user.id, "Bien empecemos de nuevo")
        solicitarvacaciones_cmd(msg)
    except Exception as err:
        exception_handler(str(err), negacion_fechas.__name__, call.from_user.id)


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
    except Exception as err:
        exception_handler(str(err), confirmacion_dias.__name__, call.from_user.id)


@bot.callback_query_handler(func=lambda call: call.data.startswith("no_d"))
def negacion_dias(call: types.CallbackQuery):
    try:
        bot.send_chat_action(call.from_user.id, "typing")
        bot.delete_message(call.from_user.id, call.message.id)
        bot.send_message(call.from_user.id, "Bien entonces de nuevo")
        tf.temp_last_data_eraser(str(call.from_user.id), DATA_DIVIDER)
        bot.send_chat_action(call.from_user.id, "typing")
        rplymrkup = types.ForceReply()
        msg = bot.send_message(call.from_user.id, Sol_dias_pre, reply_markup=rplymrkup)
        bot.register_next_step_handler(msg, reg_dias)
    except Exception as err:
        exception_handler(str(err), negacion_dias.__name__, call.from_user.id)


@bot.callback_query_handler(func=lambda call: call.data.startswith("si_pm"))
def pre_conf_motivo_af(call: types.CallbackQuery):
    try:
        bot.delete_message(call.from_user.id, call.message.id)
        bot.send_chat_action(call.from_user.id, "typing")
        rplymrkup = types.ForceReply()
        msg = bot.send_message(call.from_user.id, Sol_mot, reply_markup=rplymrkup)
        bot.register_next_step_handler(msg, motivo_reg)
    except Exception as err:
        exception_handler(str(err), pre_conf_motivo_af.__name__, call.from_user.id)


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
    except Exception as err:
        exception_handler(str(err), pre_conf_motivo.__name__, call.from_user.id)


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
    except Exception as err:
        exception_handler(str(err), confirmacion_motivo.__name__, call.from_user.id)


@bot.callback_query_handler(func=lambda call: call.data.startswith("no_m"))
def negacion_motivo(call: types.CallbackQuery):
    try:
        bot.send_chat_action(call.from_user.id, "typing")
        bot.delete_message(call.from_user.id, call.message.id)
        rplymrkup1 = types.ForceReply()
        tf.temp_last_data_eraser(str(call.from_user.id), DATA_DIVIDER)
        msg = bot.send_message(call.from_user.id, "Vale entonces escribe de nuevo el motivo", reply_markup=rplymrkup1)
        bot.register_next_step_handler(msg, motivo_reg)
    except Exception as err:
        exception_handler(str(err), negacion_motivo.__name__, call.from_user.id)


@bot.callback_query_handler(func=lambda call: call.data.startswith("p_cancel"))
def proceso_cancelado(call: types.CallbackQuery):
    try:
        bot.send_chat_action(call.from_user.id, "typing")
        bot.delete_message(call.from_user.id, call.message.id)
        tf.temp_file_finish(str(call.from_user.id))
        msg = bot.send_message(call.from_user.id, "Proceso Cancelado", reply_markup=keyboard1)
        text_received(msg)
    except Exception as err:
        exception_handler(str(err), proceso_cancelado.__name__, call.from_user.id)


@bot.callback_query_handler(func=lambda call: call.data.startswith("si_spc"))
def cancelar_sol(call: types.CallbackQuery):
    try:
        spc_data_raw = str(call.data)
        spc_data_raw = spc_data_raw.replace("si_spc:", "")
        spc_data_holder = spc_data_raw.split(";")
        spc_data = spc_data_holder[1]
        spc_status = spc_data_holder[0]
        bot.delete_message(call.from_user.id, call.message.id)
        bot.send_chat_action(call.from_user.id, "typing")
        if check_user(str(call.from_user.id)):
            conn8 = pyodbc.connect(FULL_CONNECTION_STR)
            cursor8 = conn8.cursor()
            query7 = "UPDATE  [GLSYS_WatchDog].dbo.[GLSYS_Vacaciones_tl] SET Status = 'X' WHERE id_solicitud  = '" \
                     + spc_data + "';"
            cursor8.execute(query7)
            cursor8.commit()
            cursor8.close()
            conn8.close()
            bot.send_chat_action(call.from_user.id, 'choose_sticker')
            bot.send_sticker(call.from_user.id, st.s_despair)
            bot.send_chat_action(call.from_user.id, 'typing')
            match spc_status:
                case RequestStatus.STAT_APPROVED_MAN:
                    bot.send_message(call.from_user.id, Sol_c_after_approval_sup, reply_markup=keyboard1)
                case RequestStatus.STAT_PENDING_GEN:
                    bot.send_message(call.from_user.id, Sol_c_before_approval, reply_markup=keyboard1)
                case RequestStatus.STAT_APPROVED_RH:
                    bot.send_message(call.from_user.id, Sol_c_after_approval_rh, reply_markup=keyboard1)
                case RequestStatus.STAT_APPROVED_RH_CH:
                    bot.send_message(call.from_user.id, Sol_c_after_approval_rh, reply_markup=keyboard1)
                case RequestStatus.STAT_APPROVED_MAN_CH:
                    bot.send_message(call.from_user.id, Sol_c_after_approval_sup, reply_markup=keyboard1)
                case _:
                    bot.send_message(call.from_user.id, Sol_c, reply_markup=keyboard1)

    except Exception as err:
        exception_handler(str(err), cancelar_sol.__name__, call.from_user.id)


@bot.callback_query_handler(func=lambda call: call.data.startswith("no_spc"))
def cancelar_sol(call: types.CallbackQuery):
    try:
        bot.send_chat_action(call.from_user.id, "typing")
        bot.delete_message(call.from_user.id, call.message.id)
        bot.send_message(call.from_user.id, Entendido, reply_markup=keyboard1)
        bot.send_sticker(call.from_user.id, st.s_ok)
    except Exception as err:
        exception_handler(str(err), cancelar_sol.__name__, call.from_user.id)


@bot.callback_query_handler(func=lambda call: call.data.startswith("Sol:"))
def admin_sol_options(call: types.CallbackQuery):
    try:
        usr_id = call.from_user.id
        bot.send_message(usr_id, "Entendido")
        sol_id = str(call.data)
        sol_id = sol_id.strip("Sol:")
        conn_sol = pyodbc.connect(FULL_CONNECTION_STR)
        cursor_sol = conn_sol.cursor()
        query_sol = "SELECT TOP 10 id_solicitud, FORMAT(Fecha_solicitud, 'dd/MM/yyyy') as Fecha_solicitud," \
                    "FORMAT(Fecha_inicio,'dd/MM/yyyy') as Fecha_inicio , FORMAT(Fecha_fin,'dd/MM/yyyy') as " \
                    "Fecha_fin, Motivo, Status FROM [GLSYS_WatchDog].dbo.[GLSYS_Vacaciones_tl] WHERE id_solicitud = '"\
                    + sol_id + "';"
        cursor_sol.execute(query_sol)
        data = cursor_sol.fetchone()
        work_in_progress_callback(call.message.id, usr_id)
        status = data.Status
        status = status.strip()
        match status:
            case RequestStatus.STAT_PENDING_GEN:
                bot.send_chat_action(usr_id, "choose_sticker")
                bot.send_sticker(usr_id, st.s_time_meh)
                bot.send_chat_action(usr_id, 'typing')
                bot.send_message(usr_id, "Ls datos son:\n" +
                                 "ID: " + str(data.id_solicitud) + "\n" +
                                 "Fecha de solicitud: " + str(data.Fecha_solicitud) + "\n" +
                                 "Fecha de inicio Solicitada: " + str(data.Fecha_inicio) + "\n" +
                                 "Fechá de reincorporacón Solicitada: " + str(data.Fecha_fin) + "\n" +
                                 "Status: Pendiente de revisión general\n" + Sol_pending_query)
                confirmar_markup = types.InlineKeyboardMarkup(row_width=2)
                b_si = types.InlineKeyboardButton("Si!", callback_data="si_spc:" + status + ";"
                                                                       + str(data.id_solicitud))
                b_no = types.InlineKeyboardButton("No, Solo quería revisar", callback_data="no_spc")
                confirmar_markup.add(b_si, b_no)
                bot.send_message(call.from_user.id, "¿Quieres Cancelarla?", reply_markup=confirmar_markup)
            case RequestStatus.STAT_APPROVED_RH:
                bot.send_chat_action(usr_id, "choose_sticker")
                bot.send_sticker(usr_id, st.s_time_like)
                bot.send_chat_action(usr_id, 'typing')
                bot.send_message(usr_id, "Ls datos son:\n" +
                                 "ID: " + str(data.id_solicitud) + "\n" +
                                 "Fecha de solicitud: " + str(data.Fecha_solicitud) + "\n" +
                                 "Fecha de inicio Solicitada: " + str(data.Fecha_inicio) + "\n" +
                                 "Fechá de reincorporacón Solicitada: " + str(data.Fecha_fin) + "\n" +
                                 "Status: Aprovada por RH\n" + Sol_pending_query)
                confirmar_markup = types.InlineKeyboardMarkup(row_width=2)
                b_si = types.InlineKeyboardButton("Si!", callback_data="si_spc:" + status + ";"
                                                                       + str(data.id_solicitud))
                b_no = types.InlineKeyboardButton("No, Solo quería revisar", callback_data="no_spc")
                confirmar_markup.add(b_si, b_no)
                bot.send_message(call.from_user.id, "¿Quieres Cancelarla?", reply_markup=confirmar_markup)
            case RequestStatus.STAT_APPROVED_GEN:
                bot.send_chat_action(usr_id, "choose_sticker")
                bot.send_sticker(usr_id, st.s_cheer_cup)
                bot.send_chat_action(usr_id, 'typing')
                bot.send_message(usr_id, "Ls datos son:\n" +
                                 "ID: " + str(data.id_solicitud) + "\n" +
                                 "Fecha de solicitud: " + str(data.Fecha_solicitud) + "\n" +
                                 "Fecha de inicio Solicitada: " + str(data.Fecha_inicio) + "\n" +
                                 "Fechá de reincorporacón Solicitada: " + str(data.Fecha_fin) + "\n" +
                                 "Status: Aprovada\n" + Sol_pending_query)
            case RequestStatus.STAT_APPROVED_MAN:
                bot.send_chat_action(usr_id, "choose_sticker")
                bot.send_sticker(usr_id, st.s_time_like)
                bot.send_chat_action(usr_id, 'typing')
                bot.send_message(usr_id, "Ls datos son:\n" +
                                 "ID: " + str(data.id_solicitud) + "\n" +
                                 "Fecha de solicitud: " + str(data.Fecha_solicitud) + "\n" +
                                 "Fecha de inicio Solicitada: " + str(data.Fecha_inicio) + "\n" +
                                 "Fechá de reincorporacón Solicitada: " + str(data.Fecha_fin) + "\n" +
                                 "Status: Aprovada por supervisor\n" + Sol_pending_query)
                confirmar_markup = types.InlineKeyboardMarkup(row_width=2)
                b_si = types.InlineKeyboardButton("Si!", callback_data="si_spc:" + status + ";"
                                                                       + str(data.id_solicitud))
                b_no = types.InlineKeyboardButton("No, Solo quería revisar", callback_data="no_spc")
                confirmar_markup.add(b_si, b_no)
                bot.send_message(call.from_user.id, "¿Quieres Cancelarla?", reply_markup=confirmar_markup)
            case RequestStatus.STAT_APPROVED_GEN_CH:
                bot.send_message(usr_id, Placeholder)
            case RequestStatus.STAT_APPROVED_MAN_CH:
                bot.send_message(usr_id, Placeholder)
            case RequestStatus.STAT_APPROVED_RH_CH:
                bot.send_message(usr_id, Placeholder)
            case RequestStatus.STAT_REJ_GEN:
                bot.send_chat_action(usr_id, "choose_sticker")
                bot.send_sticker(usr_id, st.s_confused_emoji)
                bot.send_chat_action(usr_id, 'typing')
                bot.send_message(usr_id, "Ls datos son:\n" +
                                 "ID: " + str(data.id_solicitud) + "\n" +
                                 "Fecha de solicitud: " + str(data.Fecha_solicitud) + "\n" +
                                 "Fecha de inicio Solicitada: " + str(data.Fecha_inicio) + "\n" +
                                 "Fechá de reincorporacón Solicitada: " + str(data.Fecha_fin) + "\n" +
                                 "Status: Denegada\n")
            case RequestStatus.STAT_REJ_RH:
                bot.send_chat_action(usr_id, "choose_sticker")
                bot.send_sticker(usr_id, st.s_confused_emoji)
                bot.send_chat_action(usr_id, 'typing')
                bot.send_message(usr_id, "Ls datos son:\n" +
                                 "ID: " + str(data.id_solicitud) + "\n" +
                                 "Fecha de solicitud: " + str(data.Fecha_solicitud) + "\n" +
                                 "Fecha de inicio Solicitada: " + str(data.Fecha_inicio) + "\n" +
                                 "Fechá de reincorporacón Solicitada: " + str(data.Fecha_fin) + "\n" +
                                 "Status: Denegada por RH\n")
            case RequestStatus.STAT_REJ_MAN:
                bot.send_chat_action(usr_id, "choose_sticker")
                bot.send_sticker(usr_id, st.s_confused_emoji)
                bot.send_chat_action(usr_id, 'typing')
                bot.send_message(usr_id, "Ls datos son:\n" +
                                 "ID: " + str(data.id_solicitud) + "\n" +
                                 "Fecha de solicitud: " + str(data.Fecha_solicitud) + "\n" +
                                 "Fecha de inicio Solicitada: " + str(data.Fecha_inicio) + "\n" +
                                 "Fechá de reincorporacón Solicitada: " + str(data.Fecha_fin) + "\n" +
                                 "Status: Denegada por Supervisor\n" )
            case RequestStatus.STAT_CANCELED_BF_A:
                bot.send_chat_action(usr_id, "choose_sticker")
                bot.send_sticker(usr_id, st.s_confused_emoji)
                bot.send_chat_action(usr_id, 'typing')
                bot.send_message(usr_id, "Ls datos son:\n" +
                                 "ID: " + str(data.id_solicitud) + "\n" +
                                 "Fecha de solicitud: " + str(data.Fecha_solicitud) + "\n" +
                                 "Fecha de inicio Solicitada: " + str(data.Fecha_inicio) + "\n" +
                                 "Fechá de reincorporacón Solicitada: " + str(data.Fecha_fin) + "\n" +
                                 "Status: Cancelada antes de ser aprovada\n")
            case RequestStatus.STAT_CANCELED_AF_A_GEN:
                bot.send_chat_action(usr_id, "choose_sticker")
                bot.send_sticker(usr_id, st.s_confused_emoji)
                bot.send_chat_action(usr_id, 'typing')
                bot.send_message(usr_id, "Ls datos son:\n" +
                                 "ID: " + str(data.id_solicitud) + "\n" +
                                 "Fecha de solicitud: " + str(data.Fecha_solicitud) + "\n" +
                                 "Fecha de inicio Solicitada: " + str(data.Fecha_inicio) + "\n" +
                                 "Fechá de reincorporacón Solicitada: " + str(data.Fecha_fin) + "\n" +
                                 "Status: Cancelada después de ser aprovada\n")
            case RequestStatus.STAT_CANCELED_AF_A_RH:
                bot.send_chat_action(usr_id, "choose_sticker")
                bot.send_sticker(usr_id, st.s_confused_emoji)
                bot.send_chat_action(usr_id, 'typing')
                bot.send_message(usr_id, "Ls datos son:\n" +
                                 "ID: " + str(data.id_solicitud) + "\n" +
                                 "Fecha de solicitud: " + str(data.Fecha_solicitud) + "\n" +
                                 "Fecha de inicio Solicitada: " + str(data.Fecha_inicio) + "\n" +
                                 "Fechá de reincorporacón Solicitada: " + str(data.Fecha_fin) + "\n" +
                                 "Status: Cancelada después de ser aprovada por RH\n")
            case RequestStatus.STAT_CANCELED_AF_A_MAN:
                bot.send_chat_action(usr_id, "choose_sticker")
                bot.send_sticker(usr_id, st.s_confused_emoji)
                bot.send_chat_action(usr_id, 'typing')
                bot.send_message(usr_id, "Ls datos son:\n" +
                                 "ID: " + str(data.id_solicitud) + "\n" +
                                 "Fecha de solicitud: " + str(data.Fecha_solicitud) + "\n" +
                                 "Fecha de inicio Solicitada: " + str(data.Fecha_inicio) + "\n" +
                                 "Fechá de reincorporacón Solicitada: " + str(data.Fecha_fin) + "\n" +
                                 "Status: Cancelada después de ser aprovada por el supervisor\n" )
            case _:
                bot.send_message(usr_id, Placeholder)
    except Exception as err:
        exception_handler(str(err), admin_sol_options.__name__, call.from_user.id)


@bot.callback_query_handler(func=lambda call: call.data.startswith("Res_sol:"))
def res_sol_options(call: types.CallbackQuery):
    try:
        bot.delete_message(call.from_user.id, call.message.id)
        call_data_raw = str(call.data)
        call_data_raw = call_data_raw.replace("Res_sol:", "")
        call_data_alm = call_data_raw.split(";")
        print(call_data_alm)
        sol_data_raw = str(call.data)
        sol_data_raw = sol_data_raw.strip("Res_sol:")
        sol_data_raw = sol_data_raw.strip("rh;")
        sol_data_raw = sol_data_raw.strip("sup;")
        sol_data_holder = sol_data_raw.split(';')
        sol_id = sol_data_holder[0]
        conn_sol = pyodbc.connect(FULL_CONNECTION_STR)
        cursor_sol = conn_sol.cursor()
        query_sol = "SELECT TOP 10 id_solicitud, FORMAT(Fecha_solicitud, 'dd/MM/yyyy') as Fecha_solicitud," \
                    "FORMAT(Fecha_inicio,'dd/MM/yyyy') as Fecha_inicio , FORMAT(Fecha_fin,'dd/MM/yyyy') as " \
                    "Fecha_fin, Motivo, Status FROM [GLSYS_WatchDog].dbo.[GLSYS_Vacaciones_tl] WHERE id_solicitud = '" \
                    + sol_id + "';"
        print(query_sol)
        cursor_sol.execute(query_sol)
        data = cursor_sol.fetchone()
        usr_id = call.from_user.id
        bot.send_chat_action(usr_id, 'choose_sticker')
        bot.send_sticker(usr_id, st.s_like_emoji)
        bot.send_chat_action(usr_id, 'typing')
        confirmar_markup = types.InlineKeyboardMarkup(row_width=1)
        b_si = types.InlineKeyboardButton("¡Autorizala!", callback_data="Allow_sol_c:" + call_data_alm[0] + ";"
                                                                        + sol_id + ";" + sol_data_holder[1])
        b_no = types.InlineKeyboardButton("Negarla :/", callback_data="Deny_sol_c:" + call_data_alm[0] + ";" + sol_id
                                                                      + ";" + sol_data_holder[1])
        b_change = types.InlineKeyboardButton("Necesito Corregir algo", callback_data="change_data")
        b_cancel = types.InlineKeyboardButton("Cambie de opinion, lo revisaré mas tarde", callback_data="p_cancel")
        confirmar_markup.add(b_si, b_no, b_change, b_cancel)
        bot.send_message(usr_id, "Ls datos son:\n" +
                         "ID: " + str(data.id_solicitud) + "\n" +
                         "Fecha de solicitud: " + str(data.Fecha_solicitud) + "\n" +
                         "Fecha de inicio Solicitada: " + str(data.Fecha_inicio) + "\n" +
                         "Fechá de reincorporacón Solicitada: " + str(data.Fecha_fin) + "\n")
        bot.send_message(usr_id, "¿Qué quieres hacer con esta solicitud?", reply_markup=confirmar_markup)
    except Exception as err:
        exception_handler(str(err), res_sol_options.__name__, call.from_user.id)


@bot.callback_query_handler(func=lambda call: call.data.startswith("res_snooze_sol"))
def res_sol_snooze(call: types.CallbackQuery):
    try:
        bot.delete_message(call.from_user.id, call.message.id)
        bot.send_sticker(call.from_user.id, st.s_like_cup)
        bot.send_message(call.from_user.id, Sol_snooze)
    except Exception as err:
        exception_handler(str(err), res_sol_snooze.__name__, call.from_user.id)


@bot.callback_query_handler(func=lambda call: call.data.startswith("Allow_sol_c:"))
def res_sol_allow(call: types.CallbackQuery):
    try:
        bot.delete_message(call.from_user.id, call.message.id)
        bot.send_message(call.from_user.id, Sol_auth_allow_start)
        call_data_raw = str(call.data)
        call_data_raw = call_data_raw.replace("Allow_sol_c:", "")
        call_data_holder = call_data_raw.split(";")
        query_par = "SELECT Status, Fecha_solicitud FROM [GLSYS_Watchdog].dbo.[GLSYS_Vacaciones_tl] WHERE " \
                    "id_solicitud = '" + call_data_holder[1] + "' "
        if call_data_holder[0] == "rh":
            query_where = "AND (Status = '" + RequestStatus.STAT_PENDING_GEN + "' OR  Status = '" + \
                          RequestStatus.STAT_APPROVED_MAN + "' OR Status = '" + RequestStatus.STAT_APPROVED_MAN_CH+"');"
        elif call_data_holder[0] == "sup":
            query_where = "AND (Status = '" + RequestStatus.STAT_PENDING_GEN + "' OR  Status = '" + \
                          RequestStatus.STAT_APPROVED_RH + "' OR Status = '" + RequestStatus.STAT_APPROVED_RH_CH + "');"
        else:
            query_where = " "
        query = query_par + query_where
        conn_sol = pyodbc.connect(FULL_CONNECTION_STR)
        cursor_sol = conn_sol.cursor()
        cursor_sol.execute(query)
        data = cursor_sol.fetchone()
        if data:
            status = data.Status
            status = status.strip()
            fecha_sol = str(data.Fecha_solicitud)
            if status == RequestStatus.STAT_PENDING_GEN and call_data_holder[0] == "rh":
                query_set = "UPDATE  [GLSYS_Watchdog].dbo.[GLSYS_Vacaciones_tl] SET Status  = '" + \
                            RequestStatus.STAT_APPROVED_RH + "' WHERE id_solicitud = '" + call_data_holder[1] + "'"
                print(query_set)
                cursor_sol.execute(query_set)
                cursor_sol.commit()
                bot.send_message(call.from_user.id, Sol_auth_allow_finish_rh)
                bot.send_message(ADMIN_ID, "Solicitud " + call_data_holder[1] + " Aprovada por RH")
                bot.send_sticker(call_data_holder[2], st.s_like_cup)
                bot.send_message(call_data_holder[2], Sol_notify_accepted + Sol_notify_accepted_rh + fecha_sol
                                 + Sol_notify_accepted_rh_1)
            elif status == RequestStatus.STAT_PENDING_GEN and call_data_holder[0] == "sup":
                query_set = "UPDATE  [GLSYS_Watchdog].dbo.[GLSYS_Vacaciones_tl] SET Status  = '" + \
                            RequestStatus.STAT_APPROVED_MAN + "' WHERE id_solicitud = '" + call_data_holder[1] + "'"
                print(query_set)
                cursor_sol.execute(query_set)
                cursor_sol.commit()
                bot.send_message(call.from_user.id, Sol_auth_allow_finish_sup)
                bot.send_sticker(call_data_holder[2], st.s_like_cup)
                bot.send_message(call_data_holder[2], Sol_notify_accepted + Sol_notify_accepted_sup + fecha_sol
                                 + Sol_notify_accepted_sup_1)
            elif (status == RequestStatus.STAT_APPROVED_RH and call_data_holder[0] == "sup") \
                    or (status == RequestStatus.STAT_APPROVED_MAN and call_data_holder[0] == "rh"):
                bot.send_message(call.from_user.id, Sol_auth_allow_already)
                query_set = "UPDATE  [GLSYS_Watchdog].dbo.[GLSYS_Vacaciones_tl] SET Status  = '" + \
                            RequestStatus.STAT_APPROVED_GEN + "' WHERE id_solicitud = '" + call_data_holder[1] + "'"
                print(query_set)
                cursor_sol.execute(query_set)
                cursor_sol.commit()
                bot.send_message(call.from_user.id, Sol_auth_allow_finish_gen)
                bot.send_message(RH_ID, "Solicitud " + call_data_holder[1] + " Aprovada")
                bot.send_sticker(call_data_holder[2], st.s_cheer_cup)
                bot.send_message(call_data_holder[2], Sol_notify_accepted + Sol_notify_finish + fecha_sol
                                 + Sol_notify_accepted_finish)
        else:
            bot.send_message(call.from_user.id, "whuhappen", reply_markup=keyboard1)
        cursor_sol.close()
        conn_sol.close()
    except Exception as err:
        exception_handler(str(err), res_sol_allow.__name__, call.from_user.id)


@bot.callback_query_handler(func=lambda call: call.data.startswith("Deny_sol_c:"))
def res_sol_deny(call: types.CallbackQuery):
    try:
        bot.delete_message(call.from_user.id, call.message.id)
        bot.send_message(call.from_user.id, Sol_auth_reject_start)
        call_data_raw = str(call.data)
        call_data_raw = call_data_raw.replace("Deny_sol_c:", "")
        call_data_holder = call_data_raw.split(";")
        query_par = "SELECT Status, Fecha_solicitud FROM [GLSYS_Watchdog].dbo.[GLSYS_Vacaciones_tl] WHERE " \
                    "id_solicitud = '" + call_data_holder[1] + "' "
        if call_data_holder[0] == "rh":
            query_where = "AND (Status = '" + RequestStatus.STAT_PENDING_GEN + "' OR  Status = '" + \
                          RequestStatus.STAT_APPROVED_MAN + "' OR Status = '" + RequestStatus.STAT_APPROVED_MAN_CH + \
                          "');"
        elif call_data_holder[0] == "sup":
            query_where = "AND (Status = '" + RequestStatus.STAT_PENDING_GEN + "' OR  Status = '" + \
                          RequestStatus.STAT_APPROVED_RH + "' OR Status = '" + RequestStatus.STAT_APPROVED_RH_CH + "');"
        else:
            query_where = " "
        query = query_par + query_where
        print(query)
        conn_sol = pyodbc.connect(FULL_CONNECTION_STR)
        cursor_sol = conn_sol.cursor()
        cursor_sol.execute(query)
        data = cursor_sol.fetchone()
        if data:
            print("There's data")
            print(data)
            status = data.Status
            status = status.strip()
            fecha_sol = str(data.Fecha_solicitud)
            if status == RequestStatus.STAT_PENDING_GEN and call_data_holder[0] == "rh":
                query_set = "UPDATE  [GLSYS_Watchdog].dbo.[GLSYS_Vacaciones_tl] SET Status  = '" + \
                            RequestStatus.STAT_REJ_RH + "' WHERE id_solicitud = '" + call_data_holder[1] + "'"
                print(query_set)
                cursor_sol.execute(query_set)
                cursor_sol.commit()
                bot.send_message(call.from_user.id, Sol_auth_reject_finish_rh)
                bot.send_message(ADMIN_ID, "Solicitud " + call_data_holder[1] + " denegada por RH")
                bot.send_sticker(call_data_holder[2], st.s_confused_emoji)
                bot.send_message(call_data_holder[2], Sol_notify_rejected + Sol_notify_rejected_rh + fecha_sol
                                 + Sol_notify_rejected_rh_1)
            elif status == RequestStatus.STAT_PENDING_GEN and call_data_holder[0] == "sup":
                query_set = "UPDATE  [GLSYS_Watchdog].dbo.[GLSYS_Vacaciones_tl] SET Status  = '" + \
                            RequestStatus.STAT_REJ_MAN + "' WHERE id_solicitud = '" + call_data_holder[1] + "'"
                print(query_set)
                cursor_sol.execute(query_set)
                cursor_sol.commit()
                bot.send_message(call.from_user.id, Sol_auth_reject_finish_sup)
                bot.send_sticker(call_data_holder[2], st.s_confused_emoji)
                bot.send_message(call_data_holder[2], Sol_notify_rejected + Sol_notify_rejected_sup + fecha_sol
                                 + Sol_notify_rejected_sup_1)
            elif (status == RequestStatus.STAT_APPROVED_RH and call_data_holder[0] == "sup") \
                    or (status == RequestStatus.STAT_APPROVED_MAN and call_data_holder[0] == "rh"):
                bot.send_message(call.from_user.id, Sol_auth_allow_already)
                query_set = "UPDATE  [GLSYS_Watchdog].dbo.[GLSYS_Vacaciones_tl] SET Status  = '" + \
                            RequestStatus.STAT_REJ_GEN + "' WHERE id_solicitud = '" + call_data_holder[1] + "'"
                print(query_set)
                cursor_sol.execute(query_set)
                cursor_sol.commit()
                bot.send_message(call.from_user.id, Sol_auth_reject_finish_gen)
                bot.send_message(RH_ID, "Solicitud " + call_data_holder[1] + " Denegada")
                bot.send_sticker(call_data_holder[2], st.s_confused_emoji)
                bot.send_message(call_data_holder[2], Sol_notify_rejected + Sol_notify_finish + fecha_sol
                                 + Sol_notify_rejected_finish)
        else:
            bot.send_message(call.from_user.id, "whuhappen", reply_markup=keyboard1)
        cursor_sol.close()
        conn_sol.close()
    except Exception as err:
        exception_handler(str(err), res_sol_deny.__name__, call.from_user.id)


@bot.callback_query_handler(func=lambda call: call.data.startswith("si_o_name:"))
def id_emp_known(call: types.CallbackQuery):
    try:
        bot.delete_message(call.from_user.id, call.message.id)
        msg = bot.send_message(call.from_user.id, Sol_o_req_id_emp_2, reply_markup=types.ForceReply())
        bot.register_next_step_handler(msg, get_emp_data)
    except Exception as err:
        exception_handler(str(err), id_emp_known.__name__, call.from_user.id)


@bot.callback_query_handler(func=lambda call: call.data.startswith("no_o_name"))
def id_emp_unknown(call: types.CallbackQuery):
    try:
        bot.delete_message(call.from_user.id, call.message.id)
        msg = bot.send_message(call.from_user.id, Sol_o_req_nom_emp, reply_markup=types.ForceReply())
        bot.register_next_step_handler(msg, data_lookup)
    except Exception as err:
        exception_handler(str(err), id_emp_known.__name__, call.from_user.id)


@bot.callback_query_handler(func=lambda call: call.data.startswith("sol_o_id_emp:"))
def id_emp_found(call: types.CallbackQuery):
    try:
        data = call.data
        data.replace("sol_o_id_emp:", "")
        bot.delete_message(call.from_user.id, call.message.id)
        bot.send_chat_action(call.from_user.id, "typing")
        bot.send_message(call.from_user.id, Sol_inicio, reply_markup=markup)
        tf.temp_data_setup(data, call.from_user.id)
        now = datetime.datetime.now()  # Get the current date
        register_temp_id(str(call.from_user.id), str(data))
        bot.send_message(
            call.from_user.id,
            "Elige una Fecha",
            reply_markup=calendar.create_calendar(
                name=calendar_1_callback.prefix,
                year=now.year,
                month=now.month,
            ),
        )
    except Exception as err:
        exception_handler(str(err), id_emp_found.__name__, call.from_user.id)


@bot.callback_query_handler(func=lambda call: call.data.startswith("retry_id_search"))
def retry_search_id(call: types.CallbackQuery):
    try:
        mrkp = types.ForceReply()
        bot.delete_message(call.from_user.id, call.message.id)
        msg = bot.send_message(call.from_user.id, Sol_o_lookup_retry, reply_markup=mrkp)
        bot.register_next_step_handler(msg, data_lookup)
    except Exception as err:
        exception_handler(str(err), retry_search_id.__name__, call.from_user.id)


@bot.callback_query_handler(func=lambda call: call.data.startswith("retry_data_search"))
def retry_search_data(call: types.CallbackQuery):
    try:
        mrkp = types.ForceReply()
        bot.delete_message(call.from_user.id, call.message.id)
        msg = bot.send_message(call.from_user.id, Sol_o_lookup_retry_2, reply_markup=mrkp)
        bot.register_next_step_handler(msg, get_emp_data)
    except Exception as err:
        exception_handler(str(err), retry_search_id.__name__, call.from_user.id)


@bot.callback_query_handler(func=lambda call: call.data.startswith("msg_diff:"))
def send_message_without_photo(call: types.CallbackQuery):
    try:
        bot.delete_message(call.from_user.id, call.message.id)
        bot.send_message(call.from_user.id, An_sending)
        send_all(str(call.from_user.id))
        bot.send_message(call.from_user.id, An_sent)
    except Exception as err:
        exception_handler(str(err), send_message_without_photo.__name__, call.from_user.id)


@bot.callback_query_handler(func=lambda call: call.data.startswith("msg_p_photo:"))
def get_photo_message(call: types.CallbackQuery):
    try:
        bot.delete_message(call.from_user.id, call.message.id)
        msg = bot.send_message(call.from_user.id, An_get_ph)
        bot.register_next_step_handler(msg, get_photo_id)
    except Exception as err:
        exception_handler(str(err), get_photo_message.__name__, call.from_user.id)


@bot.callback_query_handler(func=lambda call: call.data.startswith("p_data:"))
def send_diffusion(call: types.CallbackQuery):
    try:
        bot.delete_message(call.from_user.id, call.message.id)
        bot.send_message(call.from_user.id, An_sending)
        send_all(str(call.from_user.id), True)
        bot.send_message(call.from_user.id, An_sent)
    except Exception as err:
        exception_handler(str(err), send_diffusion.__name__, call.from_user.id)


@bot.callback_query_handler(func=lambda call: call.data.startswith("p_retry:"))
def retry_photo(call: types.CallbackQuery):
    try:
        bot.delete_message(call.from_user.id, call.message.id)
        msg = bot.send_message(call.from_user.id, An_get_ph_rt)
        tf.temp_last_data_eraser(str(call.from_user.id), DATA_DIVIDER)
        bot.send_chat_action(call.from_user.id, "typing")
        tf.temp_last_data_eraser(str(call.from_user.id), DATA_DIVIDER)
        bot.register_next_step_handler(msg, get_photo_id)
    except Exception as err:
        exception_handler(str(err),retry_photo.__name__, call.from_user.id)