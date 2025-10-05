from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q
from django.utils import timezone
from decimal import Decimal

from .models import Category, Product, Order, OrderItem, Coupon
from .forms import OrderCreateForm, CouponApplyForm
from .cart import Cart


def product_list(request, category_slug=None):
    """Список товаров с фильтрацией по категориям"""
    category = None
    categories = Category.objects.all()
    products = Product.objects.filter(available=True)
    
    if category_slug:
        category = get_object_or_404(Category, slug=category_slug)
        products = products.filter(category=category)
    
    # Поиск
    search_query = request.GET.get('search')
    if search_query:
        products = products.filter(
            Q(name__icontains=search_query) |
            Q(description__icontains=search_query) |
            Q(brand__icontains=search_query) |
            Q(model__icontains=search_query)
        )
    
    # Пагинация
    paginator = Paginator(products, 12)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'category': category,
        'categories': categories,
        'products': page_obj,
        'search_query': search_query,
    }
    return render(request, 'shop/product/list.html', context)


def product_detail(request, id, slug):
    """Детальная информация о товаре"""
    product = get_object_or_404(Product, id=id, slug=slug, available=True)
    cart = Cart(request)
    
    context = {
        'product': product,
        'cart': cart,
    }
    return render(request, 'shop/product/detail.html', context)


def cart_detail(request):
    """Детальная информация о корзине"""
    cart = Cart(request)
    coupon_apply_form = CouponApplyForm()
    
    context = {
        'cart': cart,
        'coupon_apply_form': coupon_apply_form,
    }
    return render(request, 'shop/cart/detail.html', context)


def cart_add(request, product_id):
    """Добавление товара в корзину"""
    product = get_object_or_404(Product, id=product_id)
    cart = Cart(request)
    
    quantity = int(request.POST.get('quantity', 1))
    cart.add(product=product, quantity=quantity)
    
    messages.success(request, f'Товар "{product.name}" добавлен в корзину')
    return redirect('shop:cart_detail')


def cart_remove(request, product_id):
    """Удаление товара из корзины"""
    product = get_object_or_404(Product, id=product_id)
    cart = Cart(request)
    cart.remove(product)
    
    messages.success(request, f'Товар "{product.name}" удален из корзины')
    return redirect('shop:cart_detail')


def cart_update(request, product_id):
    """Обновление количества товара в корзине"""
    product = get_object_or_404(Product, id=product_id)
    cart = Cart(request)
    
    quantity = int(request.POST.get('quantity', 1))
    cart.add(product=product, quantity=quantity, override_quantity=True)
    
    messages.success(request, f'Количество товара "{product.name}" обновлено')
    return redirect('shop:cart_detail')


def order_create(request):
    """Создание заказа"""
    cart = Cart(request)
    
    if request.method == 'POST':
        form = OrderCreateForm(request.POST)
        if form.is_valid():
            order = form.save(commit=False)
            
            # Применяем купон если есть
            coupon_id = request.session.get('coupon_id')
            if coupon_id:
                try:
                    coupon = Coupon.objects.get(id=coupon_id)
                    if coupon.active and coupon.valid_from <= timezone.now() <= coupon.valid_to:
                        order.coupon = coupon
                        order.discount = coupon.discount
                except Coupon.DoesNotExist:
                    pass
            
            order.save()
            
            # Добавляем товары из корзины в заказ
            for item in cart:
                OrderItem.objects.create(
                    order=order,
                    product=item['product'],
                    price=item['price'],
                    quantity=item['quantity']
                )
            
            # Очищаем корзину и купон
            cart.clear()
            request.session.pop('coupon_id', None)
            
            messages.success(request, f'Заказ №{order.id} успешно создан!')
            return render(request, 'shop/order/created.html', {'order': order})
    else:
        form = OrderCreateForm()
    
    context = {
        'cart': cart,
        'form': form,
    }
    return render(request, 'shop/order/create.html', context)


def coupon_apply(request):
    """Применение купона"""
    if request.method == 'POST':
        form = CouponApplyForm(request.POST)
        if form.is_valid():
            code = form.cleaned_data['code']
            try:
                coupon = Coupon.objects.get(
                    code=code,
                    active=True,
                    valid_from__lte=timezone.now(),
                    valid_to__gte=timezone.now()
                )
                request.session['coupon_id'] = coupon.id
                messages.success(request, f'Купон "{code}" применен!')
            except Coupon.DoesNotExist:
                messages.error(request, 'Неверный или недействительный купон')
    return redirect('shop:cart_detail')


def coupon_remove(request):
    """Удаление купона"""
    request.session.pop('coupon_id', None)
    messages.success(request, 'Купон удален')
    return redirect('shop:cart_detail')
