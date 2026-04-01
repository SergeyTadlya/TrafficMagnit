from datetime import datetime, timezone

from config.celery import celery_app
from config.settings import logger

from .helpers import ExchangeRates as ExchangeRatesHelper
from .models import Currency, ExchangeRates


@celery_app.task
def exchange_rates_save():
    """
    Celery task that fetches current exchange rates from the Monobank API
    and bulk-saves them to the ExchangeRates table.

    Marks all previously current rates as False and new ones to True to
    indicate that these are the current rates

    Logs an error and returns None silently if any exception occurs.
    """

    try:
        exchange_rates_helper = ExchangeRatesHelper()
        current_exchange_rate: dict = exchange_rates_helper.get_exchange_rate()
        if current_exchange_rate.get('success'):
            ExchangeRates.objects.filter(is_current=True).update(is_current=False)
            objects: list = []
            for item in current_exchange_rate.get('data', []):
                if not item.get('rateBuy') or not item.get('rateSell'):
                    continue

                currency_a_code = item.get('currencyCodeA')
                currency_b_code = item.get('currencyCodeB')
                currency_a, _ = Currency.objects.get_or_create(
                    code=currency_a_code,
                    defaults={'name': exchange_rates_helper.get_currency_name(currency_a_code)},
                )
                currency_b, _ = Currency.objects.get_or_create(
                    code=currency_b_code,
                    defaults={'name': exchange_rates_helper.get_currency_name(currency_b_code)},
                )
                obj = ExchangeRates(
                    currency_a=currency_a,
                    currency_b=currency_b,
                    rate_buy=item.get('rateBuy'),
                    rate_sell=item.get('rateSell'),
                    receipt_datetime=datetime.fromtimestamp(item.get('date'), tz=timezone.utc),
                    is_current=True,
                )
                objects.append(obj)

            ExchangeRates.objects.bulk_create(objects)

    except Exception as error:
        logger.error(f'Exception Error with saving exchange rates: {str(error)}')

    return None
