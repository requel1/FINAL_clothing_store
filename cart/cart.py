from django.conf import settings
from catalog.models import Product


class Cart:
    def __init__(self, request):
        self.session = request.session
        cart = self.session.get(settings.CART_SESSION_ID)
        if not cart:
            cart = self.session[settings.CART_SESSION_ID] = {}
        self.cart = cart

    def add(self, product, size, quantity=1):
        item_id = f"{product.id}_{size}"
        if item_id not in self.cart:
            self.cart[item_id] = {
                'quantity': 0, 
                'price': str(product.price),
                'size': size,
                'product_id': product.id
            }
        self.cart[item_id]['quantity'] += quantity
        self.save()

    def save(self):
        self.session[settings.CART_SESSION_ID] = self.cart
        self.session.modified = True

    def remove(self, product, size):
        item_id = f"{product.id}_{size}"
        if item_id in self.cart:
            del self.cart[item_id]
            self.save()

    def __iter__(self):
        product_ids = [item['product_id'] for item in self.cart.values()]
        products = Product.objects.filter(id__in=product_ids)
        product_dict = {product.id: product for product in products}
        
        for item_id, item in self.cart.items():
            product_obj = product_dict.get(item['product_id'])
            item['product'] = product_obj
            item['price'] = float(item['price'])
            item['total_price'] = item['price'] * item['quantity']
            yield item

    def update(self, product, size, quantity):
        item_id = f"{product.id}_{size}"
        if item_id in self.cart:
            if quantity > 0:
                self.cart[item_id]['quantity'] = quantity
            else:
                del self.cart[item_id]
            self.save()

    def __len__(self):
        return sum(item['quantity'] for item in self.cart.values())

    def get_total_price(self):
        return sum(float(item['price']) * item['quantity'] for item in self.cart.values())

    def clear(self):
        del self.session[settings.CART_SESSION_ID]
        self.session.modified = True
