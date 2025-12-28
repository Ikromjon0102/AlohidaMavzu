from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path, include

from content.views import home

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'), # Bosh sahifa
    path('videolar/', include('content.urls')), # Videolar bo'limi
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATICFILES_DIRS)