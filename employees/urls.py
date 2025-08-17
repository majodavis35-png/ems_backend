from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import DynamicFormViewSet, EmployeeViewSet

router = DefaultRouter()
router.register('forms', DynamicFormViewSet, basename='forms')
router.register('employees', EmployeeViewSet, basename='employees')

urlpatterns = [
    path('', include(router.urls)),
]
