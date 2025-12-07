import json
from datetime import datetime
import requests
import logging
import pandas as pd


def filter_by_date(dataframe, date_time_str):
    """Фильтрует записи по дате и времени, указанному строкой формата DD-MM-YYYY HH:MM:SS."""
    date_time_obj = datetime.strptime(date_time_str, '%d.%m.%Y %H:%M:%S')
    filtered_df = dataframe[dataframe['Дата операции'].dt.date == date_time_obj.date()]
    #print(filtered_df)
    return filtered_df



def get_card_info():
    """Функция выводит информацию по карте с применением группировки:
    последние 4 цифры карты; общая сумма расходов; кешбэк. """
    pass


def get_top_transactions():
    """ Функция отфильтровывает по сумме и выводит топ-5 в порядке уменьшения"""

