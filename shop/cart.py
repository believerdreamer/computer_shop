from decimal import Decimal
from .models import Product, Coupon
from django.utils import timezone


class Cart:
    """Корзина покупок на основе сессий"""
    
    def __init__(self, request):
        self.session = request.session
        cart = self.session.get('cart')
        if not cart:
            cart = self.session['cart'] = {}
        self.cart = cart
        self.request = request

    def add(self, product, quantity=1, override_quantity=False):
        """Добавить товар в корзину"""
        product_id = str(product.id)
        if product_id not in self.cart:
            self.cart[product_id] = {
                'quantity': 0,
                'price': str(product.price)
            }
        if override_quantity:
            self.cart[product_id]['quantity'] = quantity
        else:
            self.cart[product_id]['quantity'] += quantity
        self.save()

    def save(self):
        """Сохранить корзину в сессии"""
        self.session.modified = True

    def remove(self, product):
        """Удалить товар из корзины"""
        product_id = str(product.id)
        if product_id in self.cart:
            del self.cart[product_id]
            self.save()

    def __iter__(self):
        """Итерация по товарам в корзине"""
        product_ids = self.cart.keys()
        products = Product.objects.filter(id__in=product_ids)
        cart = self.cart.copy()
        for product in products:
            cart[str(product.id)]['product'] = product
        for item in cart.values():
            item['price'] = Decimal(item['price'])
            item['total_price'] = item['price'] * item['quantity']
            yield item

    def __len__(self):
        """Количество товаров в корзине"""
        return sum(item['quantity'] for item in self.cart.values())

    def get_total_price(self):
        """Общая стоимость корзины"""
        return sum(Decimal(item['price']) * item['quantity'] for item in self.cart.values())

    def get_total_price_with_discount(self):
        """Общая стоимость корзины с учетом скидки"""
        total = self.get_total_price()
        coupon_id = self.request.session.get('coupon_id')
        if coupon_id:
            try:
                coupon = Coupon.objects.get(id=coupon_id)
                if coupon.active and coupon.valid_from <= timezone.now() <= coupon.valid_to:
                    discount_amount = total * (coupon.discount / Decimal('100'))
                    total -= discount_amount
            except Coupon.DoesNotExist:
                pass
        return total

    def get_discount_amount(self):
        """Размер скидки"""
        total = self.get_total_price()
        coupon_id = self.request.session.get('coupon_id')
        if coupon_id:
            try:
                coupon = Coupon.objects.get(id=coupon_id)
                if coupon.active and coupon.valid_from <= timezone.now() <= coupon.valid_to:
                    return total * (coupon.discount / Decimal('100'))
            except Coupon.DoesNotExist:
                pass
        return Decimal('0')

    def get_coupon(self):
        """Получить активный купон"""
        coupon_id = self.request.session.get('coupon_id')
        if coupon_id:
            try:
                coupon = Coupon.objects.get(id=coupon_id)
                if coupon.active and coupon.valid_from <= timezone.now() <= coupon.valid_to:
                    return coupon
            except Coupon.DoesNotExist:
                pass
        return None

    def clear(self):
        """Очистить корзину"""
        del self.session['cart']
        self.save()
