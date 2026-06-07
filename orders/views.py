from django.shortcuts import render, redirect
from .models import Order, OrderItem
from cart.cart import Cart
import secrets
import string


def generate_secret_code():
    alphabet = string.ascii_uppercase + string.digits
    return ''.join(secrets.choice(alphabet) for _ in range(8))


def order_create(request):
    cart = Cart(request)

    if request.method == 'POST':
        order = Order.objects.create(
            first_name=request.POST['first_name'],
            last_name=request.POST['last_name'],
            email=request.POST['email'],
            phone=request.POST['phone'],
            address=request.POST['address'],
            city=request.POST['city'],
            secret_code=generate_secret_code()
        )

        for item in cart:
            OrderItem.objects.create(
                order=order,
                product=item['product'],
                price=item['price'],
                quantity=item['quantity'],
                size=item['size']  
            )

        cart.clear()
        return render(request, 'orders/created_order.html', {'order': order})

    return render(request, 'orders/create_order.html', {'cart': cart})


def order_status(request):
    if request.method == 'POST':
        secret_code = request.POST.get('secret_code')
        try:
            order = Order.objects.get(secret_code=secret_code)
            return render(request, 'orders/order_status.html', {'order': order})
        except Order.DoesNotExist:
            return render(request, 'orders/order_status.html', {'error': 'Заказ не найден'})

    return render(request, 'orders/order_status.html')
