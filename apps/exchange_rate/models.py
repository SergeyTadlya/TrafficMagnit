import datetime

from django.db import models

from apps.common.models import BaseModel


class ExchangeRates(BaseModel):
    currency_a_name = models.CharField(max_length=10)
    currency_a_code = models.IntegerField()
    currency_b_name = models.CharField(max_length=10)
    currency_b_code = models.IntegerField()
    rate_buy = models.FloatField()
    rate_sell = models.FloatField()
    receipt_datetime = models.DateTimeField(verbose_name='The datetime of receipt of the exchange rate')
    is_tracked = models.BooleanField(default=False)
    is_current = models.BooleanField(default=False, verbose_name='Is current rate')

    def __str__(self) -> str:
        return f'Current rate {self.currency_a_code} - {self.currency_b_name}'

    class Meta:
        verbose_name = 'Exchange Rate'
        verbose_name_plural = 'Exchange Rates'

    @staticmethod
    def convert_datetime(date_time: datetime):
        return date_time.strftime('%d/%m/%Y %H:%M:%S')
