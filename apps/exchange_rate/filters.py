from datetime import datetime, timedelta

from django_filters import rest_framework

from .models import Currency, ExchangeRates


class ConsultantsFilter(rest_framework.FilterSet):
    name = rest_framework.CharFilter(field_name='name', lookup_expr='icontains', help_text='Filter by сurrency name')
    is_tracked = rest_framework.BooleanFilter(help_text='Filter for retrieving tracked currencies')

    class Meta:
        model = Currency
        fields = ['name', 'is_tracked']


class ExchangeRatesFilter(rest_framework.FilterSet):
    currency_a = rest_framework.CharFilter(
        field_name='currency_a__name',
        lookup_expr='icontains',
        help_text='Filter by currency A name'
    )
    currency_b = rest_framework.CharFilter(
        field_name='currency_b__name',
        lookup_expr='icontains',
        help_text='Filter by currency B name'
    )
    date_from = rest_framework.CharFilter(
        method='filter_date_from',
        help_text='Start datetime inclusive (YYYY-MM-DD_HH:MM)'
    )
    date_to = rest_framework.CharFilter(
        method='filter_date_to',
        help_text='End datetime inclusive (YYYY-MM-DD_HH:MM)'
    )
    is_current = rest_framework.BooleanFilter(
        help_text='Filter for retrieving the current exchange rate'
    )

    def filter_date_from(self, queryset, name, value):
        try:
            dt = datetime.strptime(value, '%Y-%m-%d_%H:%M')

            return queryset.filter(created__gte=dt)
        except ValueError:
            return queryset

    def filter_date_to(self, queryset, name, value):
        try:
            dt = datetime.strptime(value, '%Y-%m-%d_%H:%M')

            return queryset.filter(created__lt=dt + timedelta(minutes=1))
        except ValueError:
            return queryset

    class Meta:
        model = ExchangeRates
        fields = ['currency_a', 'currency_b', 'date_from', 'date_to', 'is_current']
