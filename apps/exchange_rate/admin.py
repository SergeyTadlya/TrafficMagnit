from django.contrib import admin

from .models import ExchangeRates, Currency


@admin.register(ExchangeRates)
class ExchangeRatesAdmin(admin.ModelAdmin):
    list_display = [
        'currency_a',
        'currency_b',
        'rate_buy',
        'rate_sell',
        'receipt_datetime',
        'created',
        'is_current',
    ]
    search_fields = ['id']
    list_filter = ['is_current']
    readonly_fields = ['id', 'created', 'modified']


@admin.register(Currency)
class CurrencyAdmin(admin.ModelAdmin):
    list_display = ['name', 'code']
    readonly_fields = ['id', 'created', 'modified']
