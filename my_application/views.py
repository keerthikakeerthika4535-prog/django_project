
from django.shortcuts import render
from .models import Product

# Create your views here.
def home(request):

    return render(request, 'home.html')
def about(request):
    return render(request, 'about.html')
def contact(request):
    return render(request, 'contact.html') 
def login(request):
    return render(request, 'login.html') 
def product(request):
    products = Product.objects.all()
    return render(request, 'product.html',{'products':products})  
def signup(request):
    return render(request, 'signup.html')
def productdetails(request, pk):
    product = Product.objects.get(id=pk)
    return render(request, 'productdetails.html',{'product':product})    
