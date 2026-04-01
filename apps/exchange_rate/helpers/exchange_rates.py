import pycountry
import requests

from config.settings import logger


class ExchangeRates:
    """ Class for retrieving a list of exchange rates """

    def __init__(self):
        self.get_currency_endpoint = 'https://api.monobank.ua/bank/currency'

    @staticmethod
    def get_currency_name(code: int) -> str:
        """ Retrieving the currency name based on its code. This method uses the pycountry library. """

        currency = pycountry.currencies.get(numeric=str(code).zfill(3))

        return currency.alpha_3 if currency else str(code)

    def get_exchange_rate(self) -> dict:
        """
        Fetches the current exchange rates from the Monobank public API.

        Returns a dict with keys:
            - success (bool): True if the request succeeded.
            - status (int | None): HTTP status code, or None if no response was received.
            - data (list): Parsed JSON response body on success.
            - error (str): Error description on failure.
        """

        response = None
        try:
            response = requests.get(self.get_currency_endpoint)
            response.raise_for_status()
            logger.info(f'Exchange rates fetched successfully, status: {response.status_code}')
            result = {'success': True, 'status': response.status_code, 'data': response.json()}
        except requests.exceptions.HTTPError as error:
            logger.error(f'HTTP Error: {str(error)}')
            result = {'success': False, 'status': response.status_code, 'error': str(error)}
        except Exception as error:
            logger.error(f'Exception Error: {str(error)}')
            result = {'success': False, 'status': response.status_code if response else None, 'error': str(error)}

        return result
