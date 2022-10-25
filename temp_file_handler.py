import os
from config import *


def temp_data_setup(data, data_trigger='default'):
    try:
        if data_trigger == 'default':
            data_trigger = data
        filename = "./tempdata/" + str(data_trigger) + ".txt"
        if os.path.exists(filename):
            os.remove(filename)
        os.makedirs(os.path.dirname(filename), exist_ok=True)
        with open(filename, "w") as file:
            file.write(DATA_ID_DISC + str(data) + DATA_CONTAINER_START)
    except Exception as e:
        print(e)
    finally:
        file.close()
        # print(str(data) + ".txt created")


def temp_data_writer(name, data, delimitator):
    try:
        file = open("./tempdata/" + str(name) + ".txt", "a")
        file.write(str(data) + str(delimitator))
        file.close()
    except Exception as e:
        print(e)


def temp_file_finish(name):
    try:
        file = open("./tempdata/" + str(name) + ".txt")
        file.close()
        if os.path.exists("./tempdata/" + str(name) + ".txt"):
            os.remove("./tempdata/" + str(name) + ".txt")
            print("File " + str(name) + ".txt deleted")
        else:
            print("No such file" + str(name))
    except Exception as e:
        print(e)


def temp_last_data_eraser(name, delimitator):
    try:
        file = open("./tempdata/" + str(name) + ".txt", "r")
        pos = 0
        flags_pos = []
        existing_data = str(file.read())
        existing_data = existing_data.strip(delimitator)
        file.close()
        for c in existing_data:
            if c == delimitator:
                flags_pos.append(pos)
            pos = pos + 1

        pos = int(flags_pos[len(flags_pos) - 1])
        new_data = existing_data[0:pos + 1]
        file = open("./tempdata/" + str(name) + ".txt", "w")
        file.write(str(new_data))
        file.close()
    except Exception as e:
        print(e)


def temp_data_get(name):
    file = open("./tempdata/" + str(name) + ".txt", "r")
    data = str(file.read())
    data = data.strip(DATA_DIVIDER)
    file.close()
    data_holder = data.split(DATA_CONTAINER_START)
    id_holder = data_holder[0]
    data = data_holder[1]
    id_holder = id_holder.strip(DATA_ID_DISC)
    data = data.strip(DATA_CONTAINER_END)
    array_left = data.split(DATA_DIVIDER)
    result = [id_holder]
    for d in array_left:
        result.append(d)
    return result


def temp_file_exist(name):
    try:
        filename = "./tempdata/" + str(name) + ".txt"
        if os.path.exists(filename):
            return True
        else:
            return False
    except Exception as e:
        print(e)


def temp_file_message(usr_id, data):
    try:
        filename = "./tempdata/" + str(usr_id) + ".txt"
        if os.path.exists(filename):
            os.remove(filename)
        os.makedirs(os.path.dirname(filename), exist_ok=True)
        with open(filename, "w") as file:
            file.write(str(data) + DATA_DIVIDER)
    except Exception as e:
        print(e)
    finally:
        file.close()
