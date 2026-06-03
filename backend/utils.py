import json


FILE_NAME = "data.json"
USER_FILE = "users.json"


def read_data():
    with open(FILE_NAME, "r") as file:
        data = json.load(file)

    return data


def write_data(data):
    with open(FILE_NAME, "w") as file:
        json.dump(data, file, indent=4)


def get_next_id():
    data = read_data()

    if len(data) == 0:
        return 1

    max_id = max(complaint["id"] for complaint in data)

    return max_id + 1


def get_next_user_id():
    users = read_users()

    if len(users) == 0:
        return 1

    max_id = max(user["id"] for user in users)

    return max_id + 1


def read_users():
    with open(USER_FILE, "r") as file:
        data = json.load(file)
    
    return data


def write_users(users):
    with open(USER_FILE, "w") as file:
        json.dump(users, file, indent=4)