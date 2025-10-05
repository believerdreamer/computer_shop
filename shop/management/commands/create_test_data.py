from django.core.management.base import BaseCommand
from shop.models import Category, Product, Coupon
from decimal import Decimal


class Command(BaseCommand):
    help = 'Создание тестовых данных для магазина'

    def handle(self, *args, **options):
        # Создаем категории
        categories_data = [
            {
                'name': 'Процессоры',
                'slug': 'processors',
                'description': 'Центральные процессоры для настольных компьютеров и серверов'
            },
            {
                'name': 'Видеокарты',
                'slug': 'graphics-cards',
                'description': 'Графические карты для игр и профессиональной работы'
            },
            {
                'name': 'Материнские платы',
                'slug': 'motherboards',
                'description': 'Основные платы для сборки компьютера'
            },
            {
                'name': 'Оперативная память',
                'slug': 'ram',
                'description': 'Модули оперативной памяти DDR4 и DDR5'
            },
            {
                'name': 'Накопители',
                'slug': 'storage',
                'description': 'SSD и HDD накопители для хранения данных'
            },
        ]

        categories = {}
        for cat_data in categories_data:
            category, created = Category.objects.get_or_create(
                slug=cat_data['slug'],
                defaults=cat_data
            )
            categories[cat_data['slug']] = category
            if created:
                self.stdout.write(f'Создана категория: {category.name}')

        # Создаем товары
        products_data = [
            {
                'category': 'processors',
                'name': 'Intel Core i7-13700K',
                'slug': 'intel-core-i7-13700k',
                'description': 'Высокопроизводительный процессор Intel 13-го поколения с 16 ядрами',
                'price': Decimal('35000.00'),
                'stock': 15,
                'brand': 'Intel',
                'model': 'Core i7-13700K',
                'specifications': '''Архитектура: Raptor Lake
Количество ядер: 16 (8 P-cores + 8 E-cores)
Базовая частота: 3.4 ГГц
Максимальная частота: 5.4 ГГц
Кэш L3: 30 МБ
TDP: 125 Вт
Сокет: LGA 1700''',
                'warranty': '3 года'
            },
            {
                'category': 'processors',
                'name': 'AMD Ryzen 7 7700X',
                'slug': 'amd-ryzen-7-7700x',
                'description': 'Процессор AMD Ryzen 7000 серии на архитектуре Zen 4',
                'price': Decimal('32000.00'),
                'stock': 12,
                'brand': 'AMD',
                'model': 'Ryzen 7 7700X',
                'specifications': '''Архитектура: Zen 4
Количество ядер: 8
Количество потоков: 16
Базовая частота: 4.5 ГГц
Максимальная частота: 5.4 ГГц
Кэш L3: 32 МБ
TDP: 105 Вт
Сокет: AM5''',
                'warranty': '3 года'
            },
            {
                'category': 'graphics-cards',
                'name': 'NVIDIA GeForce RTX 4070',
                'slug': 'nvidia-geforce-rtx-4070',
                'description': 'Игровая видеокарта NVIDIA RTX 4070 с поддержкой Ray Tracing и DLSS',
                'price': Decimal('65000.00'),
                'stock': 8,
                'brand': 'NVIDIA',
                'model': 'GeForce RTX 4070',
                'specifications': '''Архитектура: Ada Lovelace
Видеопамять: 12 ГБ GDDR6X
Шина памяти: 192 бит
Базовая частота: 1920 МГц
Boost частота: 2475 МГц
TDP: 200 Вт
Интерфейс: PCIe 4.0 x16''',
                'warranty': '3 года'
            },
            {
                'category': 'graphics-cards',
                'name': 'AMD Radeon RX 7800 XT',
                'slug': 'amd-radeon-rx-7800-xt',
                'description': 'Игровая видеокарта AMD Radeon RX 7800 XT с архитектурой RDNA 3',
                'price': Decimal('55000.00'),
                'stock': 10,
                'brand': 'AMD',
                'model': 'Radeon RX 7800 XT',
                'specifications': '''Архитектура: RDNA 3
Видеопамять: 16 ГБ GDDR6
Шина памяти: 256 бит
Базовая частота: 1800 МГц
Boost частота: 2430 МГц
TDP: 263 Вт
Интерфейс: PCIe 4.0 x16''',
                'warranty': '3 года'
            },
            {
                'category': 'motherboards',
                'name': 'ASUS ROG Strix Z790-E Gaming',
                'slug': 'asus-rog-strix-z790-e-gaming',
                'description': 'Игровая материнская плата ASUS для процессоров Intel 12-13 поколения',
                'price': Decimal('25000.00'),
                'stock': 5,
                'brand': 'ASUS',
                'model': 'ROG Strix Z790-E Gaming',
                'specifications': '''Чипсет: Intel Z790
Сокет: LGA 1700
Форм-фактор: ATX
Память: DDR5 до 128 ГБ
Слоты PCIe: 3x PCIe 5.0 x16, 1x PCIe 4.0 x1
SATA: 6x SATA 6Gb/s
M.2: 4x M.2 слота
Сеть: Intel 2.5Gb Ethernet, Wi-Fi 6E''',
                'warranty': '3 года'
            },
            {
                'category': 'ram',
                'name': 'Corsair Vengeance DDR5-5600 32GB',
                'slug': 'corsair-vengeance-ddr5-5600-32gb',
                'description': 'Набор оперативной памяти Corsair DDR5 объемом 32 ГБ',
                'price': Decimal('12000.00'),
                'stock': 20,
                'brand': 'Corsair',
                'model': 'Vengeance DDR5-5600',
                'specifications': '''Тип: DDR5
Объем: 32 ГБ (2x16 ГБ)
Частота: 5600 МГц
Тайминги: CL36
Напряжение: 1.25 В
Радиаторы: Да
Профиль: XMP 3.0''',
                'warranty': 'Пожизненная'
            },
            {
                'category': 'storage',
                'name': 'Samsung 980 PRO 1TB NVMe SSD',
                'slug': 'samsung-980-pro-1tb-nvme-ssd',
                'description': 'Высокоскоростной SSD накопитель Samsung с интерфейсом PCIe 4.0',
                'price': Decimal('15000.00'),
                'stock': 25,
                'brand': 'Samsung',
                'model': '980 PRO',
                'specifications': '''Емкость: 1 ТБ
Интерфейс: PCIe 4.0 x4 NVMe
Контроллер: Samsung Elpis
Память: Samsung V-NAND 3-bit MLC
Скорость чтения: до 7000 МБ/с
Скорость записи: до 5000 МБ/с
Ресурс записи: 600 TBW
Гарантия: 5 лет''',
                'warranty': '5 лет'
            },
        ]

        for prod_data in products_data:
            category = categories[prod_data['category']]
            # Удаляем 'category' из данных, так как мы уже получили объект
            prod_data_copy = prod_data.copy()
            del prod_data_copy['category']
            
            product, created = Product.objects.get_or_create(
                slug=prod_data['slug'],
                defaults={
                    'category': category,
                    **prod_data_copy
                }
            )
            if created:
                self.stdout.write(f'Создан товар: {product.name}')

        # Создаем купоны
        coupons_data = [
            {
                'code': 'WELCOME10',
                'discount': 10,
                'valid_from': '2024-01-01 00:00:00',
                'valid_to': '2024-12-31 23:59:59',
                'active': True
            },
            {
                'code': 'SUMMER20',
                'discount': 20,
                'valid_from': '2024-06-01 00:00:00',
                'valid_to': '2024-08-31 23:59:59',
                'active': True
            },
            {
                'code': 'NEWYEAR15',
                'discount': 15,
                'valid_from': '2024-01-01 00:00:00',
                'valid_to': '2024-01-31 23:59:59',
                'active': True
            },
        ]

        for coupon_data in coupons_data:
            coupon, created = Coupon.objects.get_or_create(
                code=coupon_data['code'],
                defaults=coupon_data
            )
            if created:
                self.stdout.write(f'Создан купон: {coupon.code}')

        self.stdout.write(
            self.style.SUCCESS('Тестовые данные успешно созданы!')
        )
