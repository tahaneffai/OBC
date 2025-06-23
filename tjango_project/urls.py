from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from dashboard.views import dashboard_home

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('course_manager.urls')),
    path('', include('media_control.urls')),
    path('dashboard/', dashboard_home, name='dashboard_home'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT) 