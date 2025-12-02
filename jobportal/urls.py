from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin

urlpatterns = [
    path('api/', include('jobapp.urls')),
    path('admin/', admin.site.urls),
    path('api/auth/', include('jobapp.urls')),
    path("api/Jcompanies/", include('jobapp.urls')),

]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    
