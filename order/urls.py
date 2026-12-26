from django.urls import path

from . import views

urlpatterns = [
    path('cart/', views.cart_list, name='cart'),
    path('cart/<int:product_id>/', views.cart_add, name='cart_add'),
    path('cart/remove/<int:item_id>/', views.cart_remove, name='cart_remove'),
]
