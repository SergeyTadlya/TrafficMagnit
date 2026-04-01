from drf_spectacular.utils import extend_schema_field
from rest_framework import serializers

from .models import Currency, ExchangeRates


class CurrencyExchangeRateSerializer(serializers.ModelSerializer):
    currency_b = serializers.SerializerMethodField()

    class Meta:
        model = ExchangeRates
        exclude = ['currency_a', 'is_current']

    @staticmethod
    def get_currency_b(obj):
        return obj.currency_b.name


class CurrencySerializer(serializers.ModelSerializer):
    current_rates = serializers.SerializerMethodField(read_only=True)

    class Meta:
        model = Currency
        fields = '__all__'
        read_only_fields = ['id']

    @extend_schema_field(CurrencyExchangeRateSerializer(many=True))
    def get_current_rates(self, obj):
        rates = obj.currency_a_exchange_rates.filter(is_current=True).all()

        return CurrencyExchangeRateSerializer(rates, many=True).data


class ExchangeRateSerializer(serializers.ModelSerializer):
    class Meta:
        model = ExchangeRates
        fields = '__all__'
        depth = 2
