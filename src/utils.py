import json
from datetime import datetime
import requests
import logging
import pandas as pd


def filter_by_date(dataframe, date_time_str):
    """Фильтрует записи по диапазону дат с начала месяца по указанную дату включительно."""
    end_date = datetime.strptime(date_time_str, '%d.%m.%Y %H:%M:%S').date()
    start_date = end_date.replace(day=1)  # Начало месяца

    filtered_df = dataframe[(dataframe['Дата операции'].dt.date >= start_date) & (dataframe['Дата операции'].dt.date <= end_date)]
    return filtered_df


def get_card_info(filtered_df):
    """Функция выводит информацию по карте с применением группировки:
    последние 4 цифры карты; общая сумма расходов; кешбэк. """
    card_info = []
    grouped_cards = filtered_df.groupby('Номер карты')['Сумма операции']

    for card_number, group in grouped_cards:
        total_amount = round(group.sum(), 2)
        cashback = round(total_amount // 100, 2)

        # Приведение к стандартным типам Python (float/int)
        card_info.append({
            "last_digits": str(card_number)[-4:],  # Последние четыре цифры номера карты
            "total_spent": float(total_amount),
            "cashback": float(cashback)
        })

    return card_info


def get_top_transactions(filtered_df):
    """ Функция отфильтровывает по сумме и выводит топ-5 в порядке уменьшения"""

    top_transactions = filtered_df.nlargest(5, 'Сумма платежа')[['Дата платежа', 'Сумма платежа', 'Категория', 'Описание']]
    result = []
    for index, row in top_transactions.iterrows():
        result.append({
            "date": row['Дата платежа'],
            "amount": float(row['Сумма платежа']),
            "category": row['Категория'],
            "description": row['Описание']
        })
    return result

