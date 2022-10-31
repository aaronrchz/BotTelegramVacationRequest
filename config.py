# config.py #########################################################
# Constantes de uso esencial para el programa entre ellos, configuración para la escritura de datos en la BD asi como
# la configuración de la conexión a la misma. Asimismo el token de conexión al bot y los datos de los chats del logger,
# admin y RH
# Gen_config #########
TELEGRAM_TOKEN = "5773814759:AAHjB2Cld7UAVFYfXKpeF-7Bs3Fwr1WSkaA"
ADMIN_ID = 5101134335
RH_ID = 1453400560
RH_NAME = "Anabel"
# RH_ID = 5101134335
# RH_NAME = "yourstrully"
CHAT_LOGGER = -1001710408306
# Temp_file_config ##########
DATA_ID_DISC = '@'
DATA_CONTAINER_START = '{'
DATA_CONTAINER_END = '}'
DATA_DIVIDER = '&'
# DB config ##########
DRIVER = '{SQL SERVER}'
SERVER = '192.168.223.2'
DEFAULT_DATABASE = 'GLSYS_Watchdog'
USERID = 'GROBERLE'
PASSWORD = 'Grober1'
FULL_CONNECTION_STR = 'Driver=' + DRIVER + \
                      ';Server=' + SERVER + \
                      ';Database=' + DEFAULT_DATABASE + \
                      ';UID=' + USERID + \
                      ';PWD=' + PASSWORD + ';'
