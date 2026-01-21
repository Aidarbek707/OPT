from django.urls import path, include
from . import views
from rest_framework.routers import DefaultRouter
from .views import StudentViewSet  # API ViewSet

# DRF router түзүү
router = DefaultRouter()
router.register(r'students', StudentViewSet)  # /api/students/

urlpatterns = [
    path('', views.register, name='register'),
    path('payment/', views.payment, name='payment'),
    path('subjects/', views.subjects, name='subjects'),
    path('test/<str:subject_id>/', views.test, name='test'),
    path('result/', views.result, name='result'),

    # API URL'дери
    path('api/', include(router.urls)),
]
