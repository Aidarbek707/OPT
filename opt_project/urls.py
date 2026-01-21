from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from testapp.views import StudentViewSet  # эми иштейт

router = DefaultRouter()
router.register(r'students', StudentViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
    path('', include('testapp.urls')),
]
