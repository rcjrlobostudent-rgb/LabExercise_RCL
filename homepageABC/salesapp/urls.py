from django.urls import path
from . import views

urlpatterns = [
    path('', views.homepage, name='homepage'),
    path('login/', views.login_page, name='login'),
    path('about/', views.about_page, name='about'),
    path('contact/', views.contact_page, name='contact'),
]