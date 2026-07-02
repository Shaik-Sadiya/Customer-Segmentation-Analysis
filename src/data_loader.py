import pandas as pd
import os

def load_data(file_path):
    """
    Load customer dataset.
    """

    absolute_path = os.path.abspath(file_path)

    print("Trying to load:")
    print(absolute_path)

    if not os.path.exists(absolute_path):
        print("File does not exist!")
        return None

    df = pd.read_csv(absolute_path)

    print("Dataset Loaded Successfully!")

    return df