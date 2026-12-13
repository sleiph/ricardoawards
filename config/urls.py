from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static

from awards import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.home, name="home"),
    path("<int:year>/", views.edition, name="edition"),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
