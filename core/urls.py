from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
     path('base/', views.base, name='base'),
      path('index', views.index, name='index'),
       path('navbar', views.navbar, name='navbar'),
       path('search/', views.search,name='search'),
       path('product/<int:product_id>/', views.product_detail, name='product_detail'),



]