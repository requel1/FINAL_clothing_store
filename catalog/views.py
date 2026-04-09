from django.shortcuts import render,get_object_or_404
from .models import Product

def product_list(request):
    products = Product.objects.all()
    return render(request,'catalog/product_list.html',{'products':products})

def product_detail(request,product_id):
    product = Product.objects.get(id=product_id)
    return render(request,'catalog/product_detail.html',{'product':product})


def page_not_found(request, exception):
    return render(request, '404.html', status=404)