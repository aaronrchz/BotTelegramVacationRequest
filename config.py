# config.py #########################################################
# Constantes de uso esencial para el programa entre ellos, configuración para la escritura de datos en la BD asi como
# la configuración de la conexión a la misma. Asimismo el token de conexión al bot y los datos de los chats del logger,
# admin y RH
# Gen_config #########
TELEGRAM_TOKEN = "TOKEN"
ADMIN_ID = IDHERE
RH_ID = IDHERE
RH_NAME = "SOMEONE"
# RH_ID = IDHERE
# RH_NAME = "yourstrully"
CHAT_LOGGER = CHAT
# Temp_file_config ##########
DATA_ID_DISC = '@'
DATA_CONTAINER_START = '{'
DATA_CONTAINER_END = '}'
DATA_DIVIDER = '&'
# DB config ##########
DRIVER = '{SQL SERVER}'
SERVER = 'LOCALHOST'
DEFAULT_DATABASE = 'GLSYS_Watchdog'
USERID = 'userid'
PASSWORD = 'password'
FULL_CONNECTION_STR = 'Driver=' + DRIVER + \
                      ';Server=' + SERVER + \
                      ';Database=' + DEFAULT_DATABASE + \
                      ';UID=' + USERID + \
                      ';PWD=' + PASSWORD + ';'
