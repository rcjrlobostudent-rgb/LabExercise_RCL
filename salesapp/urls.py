# ...existing code...
from django.shortcuts import render

def homepage(request):
    return render(request, 'salesapp/homepage.html')

def login_page(request):
    return render(request, 'salesapp/login.html')

def about_page(request):
    return render(request, 'salesapp/about.html')

def contact_page(request):
    return render(request, 'salesapp/contact.html')
# ...existing code...

# ...existing code...
from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.homepage, name='homepage'),
    path('login/', views.login_page, name='login'),
    path('about/', views.about_page, name='about'),
    path('contact/', views.contact_page, name='contact'),
]
# ...existing code...