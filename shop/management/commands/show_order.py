from django.core.management.base import BaseCommand
from shop.models import Order
from decimal import Decimal


class Command(BaseCommand):
    help = 'Красивый вывод информации о заказе'

    def add_arguments(self, parser):
        parser.add_argument('order_id', type=int, help='ID заказа')

    def handle(self, *args, **options):
        order_id = options['order_id']
        
        try:
            order = Order.objects.get(id=order_id)
            self.print_order_details(order)
        except Order.DoesNotExist:
            self.stdout.write(
                self.style.ERROR(f'Заказ с ID {order_id} не найден!')
            )

    def print_order_details(self, order):
        """Красивый вывод деталей заказа"""
        
        # Заголовок
        self.stdout.write(self.style.SUCCESS('=' * 60))
        self.stdout.write(self.style.SUCCESS('           ПОДТВЕРЖДЕНИЕ ЗАКАЗА'))
        self.stdout.write(self.style.SUCCESS('=' * 60))
        
        # Информация о заказе
        self.stdout.write(f'\n📋 НОМЕР ЗАКАЗА: {self.style.SUCCESS(f"#{order.id}")}')
        self.stdout.write(f'📅 ДАТА ЗАКАЗА: {order.created.strftime("%d.%m.%Y %H:%M")}')
        self.stdout.write(f'📊 СТАТУС: {self.style.WARNING(order.get_status_display())}')
        self.stdout.write(f'💰 ОПЛАЧЕН: {"✅ Да" if order.paid else "❌ Нет"}')
        
        # Информация о клиенте
        self.stdout.write(f'\n👤 ИНФОРМАЦИЯ О КЛИЕНТЕ:')
        self.stdout.write(f'   Имя: {order.first_name} {order.last_name}')
        self.stdout.write(f'   Email: {order.email}')
        self.stdout.write(f'   Телефон: {order.phone}')
        
        # Адрес доставки
        self.stdout.write(f'\n🏠 АДРЕС ДОСТАВКИ:')
        self.stdout.write(f'   {order.address}')
        self.stdout.write(f'   {order.city}, {order.postal_code}')
        
        # Товары в заказе
        self.stdout.write(f'\n🛍️ ТОВАРЫ В ЗАКАЗЕ:')
        self.stdout.write('-' * 60)
        
        total_items = 0
        subtotal = Decimal('0')
        
        for item in order.items.all():
            item_total = item.get_cost()
            subtotal += item_total
            total_items += item.quantity
            
            self.stdout.write(f'📦 {item.product.name}')
            self.stdout.write(f'   Бренд: {item.product.brand or "Не указан"}')
            self.stdout.write(f'   Модель: {item.product.model or "Не указана"}')
            self.stdout.write(f'   Количество: {item.quantity} шт.')
            self.stdout.write(f'   Цена за единицу: {item.price:.2f} ₽')
            self.stdout.write(f'   Сумма: {item_total:.2f} ₽')
            self.stdout.write('-' * 40)
        
        # Итоги
        self.stdout.write(f'\n💰 ИТОГИ:')
        self.stdout.write(f'   Всего товаров: {total_items} шт.')
        self.stdout.write(f'   Стоимость товаров: {subtotal:.2f} ₽')
        
        # Купон и скидка
        if order.coupon:
            discount_amount = subtotal * (order.discount / Decimal('100'))
            self.stdout.write(f'   Купон: {self.style.SUCCESS(order.coupon.code)} ({order.discount}%)')
            self.stdout.write(f'   Размер скидки: {self.style.SUCCESS(f"-{discount_amount:.2f} ₽")}')
            self.stdout.write(f'   ИТОГО К ОПЛАТЕ: {self.style.SUCCESS(f"{order.get_total_cost():.2f} ₽")}')
        else:
            self.stdout.write(f'   ИТОГО К ОПЛАТЕ: {self.style.SUCCESS(f"{order.get_total_cost():.2f} ₽")}')
        
        # Подвал
        self.stdout.write(f'\n{self.style.SUCCESS("=" * 60)}')
        self.stdout.write(self.style.SUCCESS('           СПАСИБО ЗА ЗАКАЗ!'))
        self.stdout.write(self.style.SUCCESS('=' * 60))
        
        # Дополнительная информация
        self.stdout.write(f'\n📞 КОНТАКТНАЯ ИНФОРМАЦИЯ:')
        self.stdout.write(f'   Телефон: +7 (999) 123-45-67')
        self.stdout.write(f'   Email: info@computerstore.ru')
        self.stdout.write(f'   Сайт: http://127.0.0.1:8000/')
        
        self.stdout.write(f'\n✨ Ваш заказ принят в обработку!')
        self.stdout.write(f'   Менеджер свяжется с вами в ближайшее время.')
