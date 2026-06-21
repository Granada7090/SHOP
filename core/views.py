from django.shortcuts import render, get_object_or_404
from .models import Shop
def home(request):
    products = Shop.objects.all()
    return render(request, 'index.html', {'products': products})

def search(request):
    query = request.GET.get('q', '')
    results = Shop.objects.filter(title__icontains=query) if query else []
    products = Shop.objects.all()  # IMPORTANTE: para el buscador
    return render(request, 'search.html', {
        'results': results,
        'query': query,
        'products': products
    })

def index(request):
    return render(request,'index.html')
def base(request):
    return render(request,'base.html')
def navbar(request):
    return render(request,'navbar.html')

def product_detail(request, product_id):
    product = get_object_or_404(Shop, id=product_id)
    products = Shop.objects.all()  # IMPORTANTE: para el buscador
    return render(request, 'product_detail.html', {
        'product': product,
        'products': products
    })






# Create your views here.
