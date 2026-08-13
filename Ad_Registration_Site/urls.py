"""
URL configuration for Ad_Registration_Site project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from drf_spectacular.views import SpectacularSwaggerView, SpectacularAPIView
from django.contrib import admin
from django.urls import path, include
from django.conf.urls.static import static
from . import settings

# phone: 09123456789
# password: ad


urlpatterns = [
    path('schema/', SpectacularAPIView.as_view(), name='schema'),
    path('swagger/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
    path('admin/', admin.site.urls),
    path('', include("home_app.urls")),
    path('', include("account_app.urls")),
    path('ad/', include("ad_app.urls")),

    # api urls
    path('api/v1/ad/', include("ad_app.api.urls")),
    path('api/v1/account/', include("account_app.api.urls")),
]


urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)