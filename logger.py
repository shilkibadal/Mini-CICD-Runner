import json
import os
from datetime import datetime


def save_report(data):

    os.makedirs(
        "reports",
        exist_ok=True
    )

    with open(
        "reports/build_report.json",
        "w"
    ) as file:

        json.dump(
            data,
            file,
            indent=4
        )


def save_log(message):

    os.makedirs(
        "logs",
        exist_ok=True
    )

    with open(
        "logs/build.log",
        "a"
    ) as file:

        file.write(
            f"{datetime.now()} - {message}\n"
        )


def get_build_number():

    os.makedirs(
        "reports",
        exist_ok=True
    )

    file_path = "reports/build_history.json"


    if not os.path.exists(file_path):

        return 1


    with open(file_path) as file:

        history = json.load(file)


    return len(history) + 1



def save_history(build):

    file_path = "reports/build_history.json"


    if os.path.exists(file_path):

        with open(file_path) as file:
            history = json.load(file)

    else:

        history = []


    history.append(build)


    with open(file_path, "w") as file:

        json.dump(
            history,
            file,
            indent=4
        )