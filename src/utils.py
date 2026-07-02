import os


def create_folders():

    folders = [

        "outputs",

        "outputs/figures",

        "outputs/models",

        "outputs/reports"

    ]

    for folder in folders:

        os.makedirs(folder,
                    exist_ok=True)