# считать файл  и вызвать функцию из ютилз
import os.path

import pandas as pd
from utils import filter_by_date, get_card_info, get_top_transactions

def load_excel_data(file_path):
    """Функция загружает данные из excel-файла и обрабатывает их в DataFrame."""
    df = pd.read_excel(file_path)
    df['Дата операции'] = pd.to_datetime(df['Дата операции'], dayfirst=True)
    df['Сумма операции'] = df['Сумма операции'].astype(float)
    # print(df.shape)
    # print(df.head())
    return df

def get_greeting_by_hour(hour):
    """Функция возвращает приветствие «Доброе утро» / «Добрый день» / «Добрый вечер» / «Доброй ночи»
     в зависимости от текущего времени"""
    if hour >= 6 and hour < 12:
        return "Доброе утро"
    elif hour >= 12 and hour < 18:
        return "Добрый день"
    elif hour >= 18 and hour < 24:
        return "Добрый вечер"
    else:
        return "Доброй ночи"


# df = load_excel_data(r'../data/operations.xlsx')
#
# filtered_df = filter_by_date(dataframe=df, date_time_str='30.12.2021 17:50:17')
#
# print(get_card_info(filtered_df))
# print(get_top_transactions(filtered_df))
