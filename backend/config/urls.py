
from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from django.http import JsonResponse


def api_status(request):
    return JsonResponse({
        'success': True,
        'project': 'StudentHub',
        'message': 'Django API работает!',
        'version': '1.0'
    })


urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/status/', api_status),
]

if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )
