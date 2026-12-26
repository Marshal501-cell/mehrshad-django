from django.urls import path

from . import views

urlpatterns = [
    path('', views.contact, name='contact'),
    path('logout/', views.logout_view, name='logout'),
]
