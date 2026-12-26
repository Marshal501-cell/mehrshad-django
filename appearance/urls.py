from django.urls import path

from . import views

urlpatterns = [
    path('', views.personalize, name='personalize'),
]
