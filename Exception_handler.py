import sys, os
from bot_setup import *
from Flavour_Text import *


def exception_handler(err_data, flagged_name, id_usr):
    exc_type, exc_obj, exc_tb = sys.exc_info()
    file_name = os.path.split(exc_tb.tb_frame.f_code.co_filename)[1]
    bot.send_message(id_usr,Error_gen , reply_markup=keyboard1)
    bot.send_message(CHAT_LOGGER, "Error Generado en " + str(flagged_name) + ": " + str(err_data) +
                     " del tipo: " + str(exc_type) + " en del archivo: " + str(file_name) + " Linea:  " +
                     str(exc_tb.tb_lineno) + " Para usuario ")
    print(err_data)
    print(err_data, exc_type, file_name, exc_tb.tb_lineno)
