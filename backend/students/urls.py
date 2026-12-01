from django.urls import path
from .views import  StudentViewSet
from rest_framework.routers import DefaultRouter

router=DefaultRouter()
#  A router automatically generates the URL patterns for the operations supported by our viewset.

router.register('students',StudentViewSet,basename='student')

urlpatterns=router.urls