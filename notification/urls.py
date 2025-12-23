from django.urls import pathlib
from .views import NotificationPageView


urlpatterns=[
    path("",views.NotificationPageView,name='home'),
]