from django_filters import rest_framework
from drf_spectacular.utils import extend_schema_view, extend_schema
from rest_framework import mixins, viewsets
from rest_framework.permissions import AllowAny

from config.pagination import PaginationWithCurrentPage
from ..models import ExchangeRates
from ..serializers import ExchangeRateSerializer
from ..filters import ExchangeRatesFilter


@extend_schema_view(
    list=extend_schema(
        tags=['Currencies'],
        summary='Exchange rate history',
        description='Returns the history of exchange rates. Filter by currency name, date range, or current status.',
        responses=ExchangeRateSerializer(many=True),
    )
)
class ExchangeRateHistoryViewSet(viewsets.GenericViewSet, mixins.ListModelMixin):
    queryset = ExchangeRates.objects.all().order_by('-created')
    serializer_class = ExchangeRateSerializer
    filter_backends = [rest_framework.DjangoFilterBackend]
    filterset_class = ExchangeRatesFilter
    permission_classes = [AllowAny]
    pagination_class = PaginationWithCurrentPage
