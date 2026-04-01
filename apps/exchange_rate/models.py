import datetime

from django.core.exceptions import ValidationError
from django.db import models

from apps.common.models import BaseModel


class ExchangeRates(BaseModel):
    currency_a = models.ForeignKey(to='Currency', on_delete=models.PROTECT, related_name='currency_a_exchange_rates')
    currency_b = models.ForeignKey(to='Currency', on_delete=models.PROTECT, related_name='currency_b_exchange_rates')
    rate_buy = models.FloatField()
    rate_sell = models.FloatField()
    receipt_datetime = models.DateTimeField(verbose_name='The datetime of receipt of the exchange rate')
    is_current = models.BooleanField(default=False, verbose_name='Is current rate')

    def __str__(self) -> str:
        return f'Exchange Rate {self.currency_a.name} - {self.currency_b.name}'

    class Meta:
        verbose_name = 'Exchange Rate'
        verbose_name_plural = 'Exchange Rates'

    @staticmethod
    def convert_datetime(date_time: datetime):
        return date_time.strftime('%d/%m/%Y %H:%M:%S')


class Currency(BaseModel):
    name = models.CharField(max_length=10)
    code = models.IntegerField()
    is_tracked = models.BooleanField(default=False)

    def __str__(self) -> str:
        return f'{self.name} currency'

    class Meta:
        verbose_name = 'Currency'
        verbose_name_plural = 'Currencies'

    def clean(self):
        if self.name and self.code:
            queryset = Currency.objects.filter(name=self.name, code=self.name).exclude(pk=self.pk)
            if queryset.exists():
                item = queryset.first()

                raise ValidationError(f'{item.name} currency already exists')
