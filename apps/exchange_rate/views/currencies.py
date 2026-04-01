from django_filters import rest_framework
from drf_spectacular.utils import extend_schema_view, extend_schema
from rest_framework import viewsets
from rest_framework.permissions import AllowAny

from config.pagination import PaginationWithCurrentPage
from ..models import Currency
from ..serializers import CurrencySerializer
from ..filters import ConsultantsFilter


@extend_schema_view(
    retrieve=extend_schema(exclude=True),
    list=extend_schema(
        tags=['Currencies'],
        summary='List of currencies with current exchange rates',
        description='Returns all currencies. Each currency includes its current exchange rates fetched from Monobank.',
        responses=CurrencySerializer(many=True),
    ),
    create=extend_schema(
        tags=['Currencies'],
        summary='Create a currency',
        description='Adds a new currency to the system. Use is_tracked=true to immediately include it in monitoring.',
        request=CurrencySerializer,
        responses=CurrencySerializer,
    ),
    partial_update=extend_schema(
        tags=['Currencies'],
        summary='Update a currency',
        description='Partially updates a currency. Set is_tracked=true to enable monitoring or false to disable it.',
        request=CurrencySerializer,
        responses=CurrencySerializer,
    )
)
class CurrencyViewSet(viewsets.ModelViewSet):
    queryset = Currency.objects.all()
    serializer_class = CurrencySerializer
    filter_backends = [rest_framework.DjangoFilterBackend]
    filterset_class = ConsultantsFilter
    permission_classes = [AllowAny]
    pagination_class = PaginationWithCurrentPage
    http_method_names = ['get', 'post', 'patch']
