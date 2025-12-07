import json
from datetime import datetime

from views import load_excel_data, get_greeting_by_hour
from utils import filter_by_date, get_card_info, get_top_transactions
from external_api import get_currency_rates, get_stock_prices


def main_function(date_time_str):
    """Основная функция, формирующая итоговый JSON с информацией по карточкам, транзакциям, курсу валют и акциям."""
    greeting = get_greeting_by_hour(datetime.strptime(date_time_str, "%d.%m.%Y %H:%M:%S").hour)
    df = load_excel_data(file_path=r'../data/operations.xlsx')  # Загрузка исходных данных
    filtered_df = filter_by_date(df, date_time_str)  # Фильтруем по заданному диапазону дат

    cards_info = get_card_info(filtered_df)
    top_trans = get_top_transactions(filtered_df)
    currency_rates = get_currency_rates()
    stock_prices = get_stock_prices()

    final_json = {
        "greeting": greeting,
        "cards": cards_info,
        "top_transactions": top_trans,
        "currency_rates": currency_rates,
        "stock_prices": stock_prices
    }

    return json.dumps(final_json, ensure_ascii=False, indent=4)


if __name__ == '__main__':
    print(main_function('21.12.2021 17:21:58'))
