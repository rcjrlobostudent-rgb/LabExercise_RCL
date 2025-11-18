from django.shortcuts import render

def homepage(request):
    return render(request, 'salesapp/homepage.html')

def login_page(request):
    return render(request, 'salesapp/login.html')

def about_page(request):
    return render(request, 'salesapp/about.html')

def contact_page(request):
    return render(request, 'salesapp/contact.html')
