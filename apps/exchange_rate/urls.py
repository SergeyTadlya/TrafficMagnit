from rest_framework.routers import SimpleRouter

from .views import CurrencyViewSet, ExchangeRateHistoryViewSet


router = SimpleRouter()
router.register(r'currencies', CurrencyViewSet, basename='currencies')
router.register(r'history', ExchangeRateHistoryViewSet, basename='history')

urlpatterns = router.urls
