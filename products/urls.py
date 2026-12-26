from django.urls import path

from . import views

urlpatterns = [
    path('', views.product_list, name='product_list'),
    path('<int:pk>/', views.product_detail, name='product_detail'),
    path('like/', views.like_list, name='like_list'),
    path('like/<int:product_id>/', views.like_add, name='like_add'),
    path('comment/', views.comment_list, name='comment_list'),
    path('comment/<int:product_id>/', views.comment_add, name='comment_add'),
]
