import pandas as pd


def check_missing_values(df):

    return df.isnull().sum()


def remove_duplicates(df):

    df = df.drop_duplicates()

    return df


def check_duplicates(df):

    return df.duplicated().sum()


def clean_column_names(df):

    df.columns = df.columns.str.strip()

    return df