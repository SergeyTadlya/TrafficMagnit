from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.shortcuts import redirect
from django.urls import path

from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView

urlpatterns = [
    path(route='admin/', view=admin.site.urls),
    # documentation
    path(route="", view=lambda request: redirect("schema-swagger-ui")),
    path(route="api/v1/docs/", view=SpectacularSwaggerView.as_view(url_name="schema"), name="schema-swagger-ui"),
    path(route="schema/", view=SpectacularAPIView.as_view(), name="schema"),
    # apps
]

if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)