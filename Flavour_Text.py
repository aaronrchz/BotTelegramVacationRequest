from config import *
Bienvenida_notreg = "Hola, mi nombre es Rebecca"+u'\U0001F471\U0000200D\U00002640\U0000FE0F'+" , Estoy para ayudarte" \
                                                                                             ", por favor para " \
                                                                                             "iniciar" \
                                                                                            " necesito saber tu " \
                                                                                            "número de telef" \
                                                                                            + "ono, haz clic en el b" \
                                                                                              "otón *Enviar contacto* "\
                    + u'\U0001F469\U0000200D\U0001F4BB'
Bienvenida = " , Estoy para ayudarte, que puedo hacer por ti?" + u'\U0001F64B\U0000200D\U00002640\U0000FE0F, ' \
                                                                 u'esto es todo lo que puedo hacer actualmente, puedes'\
            + " seleccionar una opción tocando las letras resaltadas de color, escribir el comando abajo, usar los " \
              "botones del teclado o utilizar el menú desplegable" \
            + "\n/solicitarvacaciones -para solicitar vacaciones " + u'\U0001F3D6' \
            + "\n/consulta_dias -para ver tus días disponibles " + u'\U0001F64B\U0000200D\U00002640\U0000FE0F' \
            + "\n/solicitudpendiente -para revisar o cancelar tu última solicitud pendiente de autorización" + '\U0001F4DC'\
            + "\n/adminsolicitudes -para administrar tus solicitudes " + u'\U000026D4' + \
             u'\U00002705'\
            + "\n/comentario -para enviar algún comentario al desarrollador" + u'\U0001F469\U0000200D\U0001F527'
Bienvenida_alt = "Hola, mi nombre es Rebecca"+u'\U0001F471\U0000200D\U00002640\U0000FE0F'+" Asistente virtual de RH " \
                                                                                          "en GroberLeon "\
                + u'\U0001F9F5' + u'\U0001F9F6'+u'\U0001FAA2' + ", Estoy para ayudarte, No puedo identificar con " \
                                                                "quien hablo, vamos a conocernos..." \
                + u'\U0001F575\U0000FE0F\U0000200D\U00002640\U0000FE0F' + " Escribe /start para comenzar " + \
                 u'\U0001F469\U0000200D\U0001F4BB'
Placeholder = "Placeholder" + u'\U0001F916'
WorkInProgress = "Work in Progress" + u'\U0001F916'
Entendido = "Entendido! " + u'\U0001F44D'
Reinicio = "Reinicio exitoso " + u'\U0001F92A'
Reinicio_nn = "No hay nada que borrar" + u'\U0001F937\U0000200D\U00002640\U0000FE0F'
Sol_inicio = "Perfecto!, vamos a empezar, primero dime ¿cúal seria la fecha inicial?" + u'\U0001F4C5'
Sol_seg = "Bien, ¿ahora cual seria la fecha en la que te reincorporas?" + u'\U0001F3E2'
Sol_ver = "Perfecto, ¿las fechas son correctas? si es asi, pre siona si, si no podemos empezar de nuevo" + \
          u'\U0001F64B\U0000200D\U00002640\U0000FE0F'
Sol_mot = "Muy bien!, por ultimo necesitamos un motivo, escribelo de manera clara, recuerda que este será el " \
          "que lea el supervisor y/o gerente" + u'\U0001F469\U0000200D\U0001F4BC'
Sol_end = "Todo listo, ahora solo queda esperar a que sean autorizadas, " + u'\U0001F60E'+"  ha sido un placer poder" \
                                                                                          " ayudarte!"
Sol_dias_pre = "Ahora, ¿cuantos dias representa este perido? sí llegas a equivocarte tu supervisor o " \
               "recursos humanos puede corregirlo, pero tratemos de facilitar las cosas ¿vale?"\
               + u'\U0001F469\U0000200D\U0001F4BB' + "(recuerda utilizar solo números, sin espacio u otros" \
              " caracteres)"
Error_sol_dias = u'\U0001F916' + "Error usa solo números por favor"
Sol_dias_1 = "¡Excelente!, entonces este periodo representa: "
Sol_dias_2 = " dias de vacaciones, ¿es esto correcto?"
Sol_mot_c = "Todo listo, ¿quieres corregir algo en el motivo o ya puedo proceder con el regristro?" + u'\U0000270D'
Sol_pre_end = u'\U0001F4CC' + "Tu solicitud quedó de la siguiente manera : "
usr_denied = u'\U0001F645\U0000200D\U00002640\U0000FE0F' + "Lo siento, no estas autorizado aun para usar estos " \
                                                           "comandos, escribe /start para intentar indentificarte "
Error_date = u'\U0001F645\U0000200D\U00002640\U0000FE0F' + "Lo siento la fecha de fin no puede ser menos que la " \
                                                           "de inicio, intentemos de nuevo"
Sol_mot_toolong = u'\U0001F645\U0000200D\U00002640\U0000FE0F' + "Lo siento, escribiste mucho, trata de usar 542 " \
                                                                "caracteres usanste: "
Error_command = u'\U0001F645\U0000200D\U00002640\U0000FE0F' + "Lo siento, usaste este comando y no terminaste el " \
                                                              "proceso, busca en los mensajes de arriba, si se te " \
                                                              "solictó una respuesta con botones, solo selecciona " \
                                                              "cancelar o continua desde ahi"
Error_gen = u'\U0001F916' + "Error inesperado"
Error_limit = u'\U0001F645\U0000200D\U00002640\U0000FE0F' + "Lo siento, parece que llegaste al limite de solicitudes" \
                                                              " pendientes, antes de levantar otra tienes que esperar" \
                                                              " a que te autoricen o rechacen las anteriores, puedes " \
                                                              "consultar tus solicitudes pendientes usando el " \
                                                              "comando /solicitudpendiente"
Sol_pending_1 = u'\U0001F481\U0000200D\U00002640\U0000FE0F' + "¡Encontré que tienes solicitudes pendientes! la última" \
                                                              " es la siguiente"
Sol_pending_2 = "No podría decirte en cuanto tiempo tendría respuesta  " + \
                u'\U0001F937\U0000200D\U00002640\U0000FE0F' + " pero te avisaré cunado tenga respuesta" \
                + u'\U0001F469\U0000200D\U0001F4BB'
Sol_pending_query = "No podría decirte en cuanto tiempo tendría respuesta  " + \
                    u'\U0001F937\U0000200D\U00002640\U0000FE0F' + " pero te avisaré cunado tenga respuesta \n o " \
                                                                  "¿Quieres hacer algún cambio o cancelación?" \
                + u'\U0001F469\U0000200D\U0001F4BB'
Sol_pending_null = u'\U0001F469\U0000200D\U0001F4BB' + "No tienes solicitudes pendientes"
Sol_Rquest_mot = u'\U0001F469\U0000200D\U0001F4BB' + "Puedes redactar un motivo para tu solicitud, ¿quieres incluir " \
                                                     "alguno?"
Sol_c_before_approval = u'\U0001F469\U0000200D\U0001F4BB' + "Tu solicitud ha sido cancelada antes de ser aprovada"
Sol_c_after_approval_rh = u'\U0001F469\U0000200D\U0001F4BB' + "Tu solicitud ha sido cancelada después de ser aprovada" \
                                                              "por rh"
Sol_c_after_approval_sup = u'\U0001F469\U0000200D\U0001F4BB' + "Tu solicitud ha sido cancelada después de ser " \
                                                               "aprovada por tu supervisor"
Sol_c_after_approval = u'\U0001F469\U0000200D\U0001F4BB' + "Tu solicitud ha sido cancelada después de ser aprovada "
Sol_c = u'\U0001F469\U0000200D\U0001F4BB' + "Tu solicitud ha sido cancelada err"
Comentario_start = u'\U0001F481\U0000200D\U00002640\U0000FE0F' + " ¡Perfecto!, a continuación escribe tu comentario, " \
                   "pero, este no será anónimo, se usará tu id de usuario para identificarte, esto para evitar el" \
                                                                 " mal uso de esta función"
Comentario_end = u'\U0001F469\U0000200D\U0001F527' + "Todo listo, tus comentarios han sido enviados"
Admin_sol_bienv = u'\U0001F469\U0000200D\U0001F4BB' + "¡Entendido! puedo ver que tienes las siguientes solicitudes" \
                                                     " generadas, presiona en la que quieras administrar : "
Admin_sol_bienv_err = u'\U0001F645\U0000200D\U00002640\U0000FE0F' + "Lo siento, pero parece que no has levantado " \
                                                                    "ninguna solicitud desde que comencé a trabajar " \
                                                                    "en Grober, puedes levantar una usando el " \
                                                                    "comando /solicitarvacaciones " + \
                      u'\U0001F64B\U0000200D\U00002640\U0000FE0F'
Admin_sol_bplus = u'\U0001F469\U0000200D\U0001F4BB' + "¡Entendido! puedo ver que están siguientes solicitudes " \
                                                      "generadas y pendientes , presiona en la que quieras " \
                                                      "administrar : "
Admin_sol_bperr = u'\U0001F645\U0000200D\U00002640\U0000FE0F' + "Lo siento, pero parece que no hay solicitudes " \
                                                                    "pendientes para responder "  + \
                                                                    u'\U0001F64B\U0000200D\U00002640\U0000FE0F'
Notify_connector_gen = " Generada por: "
Notify_rh_sol_t1 = "¡Hola " + RH_NAME + "! Hay una solicitud de vacaciones nueva con ID : "
Notify_rh_sol_t2 = "Aún no ha sido autorizada por su supervisor, pero la puedes revisar y dar tu visto bueno para" \
                   " que solo tenga que ser autorizada por el supervisor, ¿Quieres revisarlo ahora?"
Notify_sup_sol_t0 = "¡Hola "
Notify_sup_sol_t1 = "! Hay una solicitud de vacaciones nueva con ID : "
Notify_sup_sol_t2 = "Aún no ha sido autorizada por recursos humanos, pero la puedes revisar y dar tu visto bueno para" \
                   " que solo tenga que ser autorizada por recursos humanos, ¿Quieres revisarlo ahora?"
Sol_snooze = "Bien, Recuerda que puedes usar el comando /responder para ver y administrar todas las solicitudes que " \
             "necesiten tu aprobación "
Sol_auth_allow_start = "¡Perfecto!, iniciemos, veamos...."
Sol_auth_allow_already = "¡Parece ser que la otra parte ya la autorizó! sigamos..."
Sol_auth_allow_finish_rh = "¡Listo! ha quedado autorizada de tu parte, solo hay que esperar al supervisor"
Sol_auth_allow_finish_sup = "¡Listo! ha quedado autorizada de tu parte, solo hay que esperar a RH"
Sol_auth_allow_finish_gen = "¡Listo! ha quedado autorizada , ¡le notificaré al solicitante!"
Sol_notify_accepted = "¡Hola!, buenas noticias para ti,"
Sol_notify_accepted_rh = " Parace ser que RH ha autorizado tu solicitud levantada el día: "
Sol_notify_accepted_sup = " Parace ser que tu supervisor ha autorizado tu solicitud levantada el día: "
Sol_notify_accepted_rh_1 = " Solo falta que tu supervisor lo haga!"
Sol_notify_accepted_sup_1 = " Solo falta que RH lo haga!"
Sol_notify_finish = "Tu solicitud levantada el día: "
Sol_notify_accepted_finish = " ¡Ha sido Completamente autorizada!"
Admin_checkout = "Puedo ver que eres admin " + u'\U0001F60E' + " perfecto entonces podemos proceder..."
Admin_menu_welcome_sup = "Estos son los comandos disponibles para los supervisores y gerentes\n usa /responder, para " \
                         "responder solicitudes pendientes o\n usa /vacaciones-otro para levantar una solicitud a " \
                         "otra persona"
Admin_menu_welcome_rh = "Estos son los comandos disponibles para RH \n usa /responder, para " \
                         "responder solicitudes pendientes o\n usa /vacacionesotro para levantar una solicitud a " \
                         "otra persona\n o usa /anuncio para mandar algún anuncio a todos los registrados en mi lista" \
                        " de contactos " + u'\U0001F92D' + "(personas que se han registrado con Rebbeca)"
Admin_menu_welcome_superuser = "Estos son los comandos disponibles para RH \n usa /responder, para " \
                         "responder solicitudes pendientes o\n usa /vacacionesotro para levantar una solicitud a " \
                         "otra persona\n o usa /anuncio para mandar algún anuncio a todos los registrados en mi lista" \
                         " de contactos " + u'\U0001F92D' + "(personas que se han registrado con Rebbeca)\n" \
                         "/sleep Para activar el timer de suspension de servicio\n/takedown para inhabilitar a un " \
                                                            "usuario"
Sol_auth_reject_finish_gen = "¡Listo! ha quedado denegada, ¡le notificaré al solicitante!"
Sol_auth_reject_start = "¡Perfecto!, iniciemos, veamos...."
Sol_auth_reject_already = "¡Parece ser que la otra parte ya la negó! sigamos..."
Sol_auth_reject_finish_rh = "¡Listo! se ha quedado denegado de tu parte, ya no podrá ser autorizada por el supervisor"
Sol_auth_reject_finish_sup = "¡Listo! se ha quedado denegado de tu parte, ya no podrá ser autorizada por el RH"
Sol_notify_rejected = "Hola, lamento informarte que,"
Sol_notify_rejected_rh = " Parace ser que RH ha denegado tu solicitud levantada el día: "
Sol_notify_rejected_sup = " Parace ser que tu supervisor ha denegado tu solicitud levantada el día: "
Sol_notify_rejected_rh_1 = " Para mas información debes consultar con ellos directamente"
Sol_notify_rejected_sup_1 = " Para mas información debes consultar con ellos directamente"
Sol_notify_rejected_finish = " Ha sido denegada aunque una de las dos partes la autorizara, para mas información" \
                             " consulta con RH y/o tu supervisor"
Sol_o_req_id_emp = "¡Ok!, ¿sabes el id de empleado de la persona que necesita la solicitud? "
Sol_o_req_nom_emp = "¡Ok!, vamos a buscarlo, usando una sola palabra, escribe el nombre, apellido paterno o apellido " \
                    "materno de la persona, (solo uno de los 3) "
Sol_o_req_no_emp_f = "Lo siento, no encontré ningún registro, ¿quieres intentar de nuevo?"
Sol_o_req_emp_f = "Estos son los registros que encontré, elige uno por favor o selecciona la opción de 'no es " \
                  "ninguno' para intentar de nuevo"
Sol_o_lookup_retry = "Bien, vuelve a escribir el nombre o apellido de la persona, recuerda usar una sola palabra"
Sol_o_lookup_retry_2 = "Bien, vuelve a escribir el id"
Sol_o_req_id_emp_2 = "¡Perfecto! Escribe el id del empleado"

An_welcome = "¡Entendido!, veamos... ¿cuál es el anuncio que quieres hacer? Escríbelo en la parte de abajo tal y como" \
             "quieres que sea visto por los demás" + u'\U0001F4DC'
An_add_p = "¡Anotado!, ahora... ¿quieres acompañar el anuncio de alguna imagen? si seleccionas (No) procederé a " \
           "difundir el anuncio" + u'\U0001F304'
An_get_ph = "¡Perfecto!, Enviame la imagen que quieres adjuntar" + u'\U0001F30C'
An_get_ph_rt = "Vale, Enviame la nueva imagen que quieres adjuntar" + u'\U0001F30C'
An_err_ph = "Lo siento, pero lo que mandaste no es una foto, intenta de nuevo"
An_ph_got = "Listo, confirma que la foto sea la correcta, si es asi presiona Si y procederé a difundir el anuncio, o " \
            "presiona No para reenviar la foto."
An_sending = "Estoy difundiendo el mensaje, por favor espera..."
An_sent = "¡El anuncio ha sido difundido!"
An_Flavour_1 = u'\U0001F4E3' + "Nuevo Anuncio\n" + u'\U0001F50E' + " Proveniente de: "
An_Flavour_2 = "\n" + u'\U0001F4C5' + " Con fecha de: "
An_Flavour_3 = "\nMensaje:\n"
