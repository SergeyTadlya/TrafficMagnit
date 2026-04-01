from django.contrib import admin

from .models import ExchangeRates


@admin.register(ExchangeRates)
class ExchangeRatesAdmin(admin.ModelAdmin):
    list_display = [
        'currency_a_name',
        'currency_b_name',
        'rate_buy',
        'rate_sell',
        'receipt_datetime',
        'is_tracked',
        'is_current',
    ]
    list_filter = ['is_tracked']
    readonly_fields = ['created', 'modified']
