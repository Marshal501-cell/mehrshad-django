from django.shortcuts import get_object_or_404, render

from .models import Product


def product_list(request):
    products = Product.objects.all()
    for product in products:
        print(product.name, product.price, product.description)
    return render(request, 'products/product_list.html', {'products': products})


def home(request):
    products = Product.objects.all()
    newest = Product.objects.order_by('-id')[:6]
    cheapest = Product.objects.order_by('price')[:6]
    return render(request, 'products/home.html', {'products': products, 'newest': newest, 'cheapest': cheapest})


def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    return render(request, 'products/product_details.html', {'product': product})
