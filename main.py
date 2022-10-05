from message_handlers import *
from callback_handlers import *
import threading
import pyodbc


# hilos  ##############################################
def receiving_message():
    bot.infinity_polling()


# main #################################################
if __name__ == '__main__':
    print("iniciando bot")
    thread_bot = threading.Thread(name="tlebot_thread", target=receiving_message)
    try:
        query = "SELECT Telegram_chat_id FROM [GLSYS_WatchDog].dbo.[GLSYS_Empleados_telegram] "
        conn = pyodbc.connect(FULL_CONNECTION_STR)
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
