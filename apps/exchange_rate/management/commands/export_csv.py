import csv
import os
import time

from django.conf import settings
from django.core.management.base import BaseCommand

from apps.exchange_rate.models import Currency


class Command(BaseCommand):
    help = 'Export currencies with their current exchange rates to a CSV file'

    def handle(self, *args, **options):
        """ Exports all currencies with their current exchange rates to CSV file in the media directory. """

        currencies = Currency.objects.all().order_by('name')
        path = os.path.join(settings.MEDIA_ROOT, f'exchange_rates_{int(time.time())}.csv')
        with open(path, 'w', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            writer.writerow(['currency', 'currency_b', 'rate_buy', 'rate_sell', 'datetime'])
            for currency in currencies:
                for rate in currency.currency_a_exchange_rates.filter(is_current=True):
                    writer.writerow([
                        currency.name,
                        rate.currency_b.name,
                        rate.rate_buy,
                        rate.rate_sell,
                        rate.convert_datetime(rate.created),
                    ])

        self.stdout.write(self.style.SUCCESS(f'CSV saved to {path}'))
