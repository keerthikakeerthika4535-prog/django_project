from django.urls import path
from .import views
urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('login/',views.login, name='login'),
    path('product/',views.product, name='product'),
    path('signup/',views.signup, name='signup'),
    path('product/<int:pk>/',views.productdetails, name='productdetails'),
]
