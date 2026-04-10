from django.shortcuts import render,get_object_or_404
from .models import Product
from django.core.paginator import Paginator



def product_detail(request,product_id):
    product = get_object_or_404(Product,id=product_id,available=True)
    return render(request,'catalog/product_detail.html',{'product':product})


def page_not_found(request, exception):
    return render(request, '404.html', status=404)


def product_list(request):
    products_list = Product.objects.filter(available=True)
    paginator = Paginator(products_list, 6)
    page_number = request.GET.get('page')
    products = paginator.get_page(page_number)
    return render(request, 'catalog/product_list.html', {'products': products})

def home(request):
    return render(request, 'catalog/home.html')