import os
import django
from datetime import datetime, timedelta
import random

# Настройка Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mysite.settings')
django.setup()

from glovo_app.models import (
    UserProfile, Category, Store, Contact, Address,
    StoreMenu, Product, Order, CourierProduct, Review
)
from django.contrib.auth.hashers import make_password


def clear_data():
    """Очистка всех данных"""
    print("Очистка базы данных...")
    Review.objects.all().delete()
    CourierProduct.objects.all().delete()
    Order.objects.all().delete()
    Product.objects.all().delete()
    StoreMenu.objects.all().delete()
    Address.objects.all().delete()
    Contact.objects.all().delete()
    Store.objects.all().delete()
    Category.objects.all().delete()
    UserProfile.objects.all().delete()
    print("База данных очищена!")


def create_users():
    """Создание пользователей"""
    print("Создание пользователей...")

    users_data = [
        # Клиенты
        {'username': 'aibek_client', 'first_name': 'Айбек', 'last_name': 'Асанов', 'email': 'aibek@mail.ru',
         'phone_number': '+996555123456', 'role': 'client'},
        {'username': 'dinara_client', 'first_name': 'Динара', 'last_name': 'Токтогулова', 'email': 'dinara@mail.ru',
         'phone_number': '+996777234567', 'role': 'client'},
        {'username': 'bekzat_client', 'first_name': 'Бекзат', 'last_name': 'Султанов', 'email': 'bekzat@mail.ru',
         'phone_number': '+996700345678', 'role': 'client'},

        # Владельцы
        {'username': 'azamat_owner', 'first_name': 'Азамат', 'last_name': 'Мамытов', 'email': 'azamat@business.kg',
         'phone_number': '+996550456789', 'role': 'owner'},
        {'username': 'nursultan_owner', 'first_name': 'Нурсултан', 'last_name': 'Абдылдаев',
         'email': 'nursultan@business.kg', 'phone_number': '+996775567890', 'role': 'owner'},
        {'username': 'gulsara_owner', 'first_name': 'Гульсара', 'last_name': 'Эсенова', 'email': 'gulsara@business.kg',
         'phone_number': '+996705678901', 'role': 'owner'},

        # Курьеры
        {'username': 'tamerlan_courier', 'first_name': 'Тамерлан', 'last_name': 'Бакиров',
         'email': 'tamerlan@courier.kg', 'phone_number': '+996555789012', 'role': 'courier'},
        {'username': 'erkin_courier', 'first_name': 'Эркин', 'last_name': 'Жусупов', 'email': 'erkin@courier.kg',
         'phone_number': '+996777890123', 'role': 'courier'},
    ]

    users = []
    for user_data in users_data:
        user = UserProfile.objects.create(
            username=user_data['username'],
            first_name=user_data['first_name'],
            last_name=user_data['last_name'],
            email=user_data['email'],
            phone_number=user_data['phone_number'],
            role=user_data['role'],
            password=make_password('password123')
        )
        users.append(user)
        print(f"  ✓ {user.first_name} {user.last_name} ({user.role})")

    return users


def create_categories():
    """Создание категорий"""
    print("\nСоздание категорий...")

    categories_data = [
        'Фастфуд',
        'Восточная кухня',
        'Кофейни',
        'Пиццерии',
        'Супермаркеты',
        'Аптеки',
        'Десерты'
    ]

    categories = []
    for cat_name in categories_data:
        category = Category.objects.create(category_name=cat_name)
        categories.append(category)
        print(f"  ✓ {cat_name}")

    return categories


def create_stores(categories, owners):
    """Создание магазинов"""
    print("\nСоздание магазинов...")

    stores_data = [
        {'category': 0, 'name': 'Burger House',
         'desc': 'Лучшие бургеры в городе! Свежие ингредиенты, сочное мясо и фирменные соусы.'},
        {'category': 1, 'name': 'Ала-Too Манты',
         'desc': 'Традиционные кыргызские манты и самса. Домашняя кухня по бабушкиным рецептам.'},
        {'category': 2, 'name': 'Coffee Dreams',
         'desc': 'Уютная кофейня с авторскими напитками. Зерна премиум-качества из разных стран.'},
        {'category': 3, 'name': 'Pizza Napoli',
         'desc': 'Настоящая итальянская пицца на тонком тесте. Готовим в дровяной печи.'},
        {'category': 4, 'name': 'Народный Супермаркет',
         'desc': 'Продукты на каждый день. Свежие овощи, фрукты, молочка и бакалея.'},
        {'category': 5, 'name': 'Фармация Здоровье',
         'desc': 'Аптека с широким ассортиментом лекарств и медицинских товаров.'},
        {'category': 6, 'name': 'Sweet Paradise',
         'desc': 'Авторские торты, пирожные и капкейки на заказ. Используем только натуральные продукты.'},
    ]

    stores = []
    for i, store_data in enumerate(stores_data):
        store = Store.objects.create(
            category=categories[store_data['category']],
            store_name=store_data['name'],
            description=store_data['desc'],
            store_image=f'store_photos/store_{i + 1}.jpg',
            owner=owners[i % len(owners)]
        )
        stores.append(store)
        print(f"  ✓ {store_data['name']}")

    return stores


def create_contacts_and_addresses(stores):
    """Создание контактов и адресов"""
    print("\nСоздание контактов и адресов...")

    contacts_data = [
        {'name': 'Администратор', 'phone': '+996555111222'},
        {'name': 'Менеджер', 'phone': '+996777333444'},
        {'name': 'Директор', 'phone': '+996700555666'},
        {'name': 'Заведующий', 'phone': '+996550777888'},
        {'name': 'Управляющий', 'phone': '+996775999000'},
        {'name': 'Координатор', 'phone': '+996705111333'},
        {'name': 'Руководитель', 'phone': '+996555444555'},
    ]

    addresses_data = [
        'ул. Чуй, 123, Бишкек',
        'мкр. Джал, 45/2, Бишкек',
        'пр. Манас, 67, Бишкек',
        'ул. Ибраимова, 89, Бишкек',
        'мкр. Аламедин-1, 12/5, Бишкек',
        'ул. Токтогула, 154, Бишкек',
        'мкр. Асанбай, 23/1, Бишкек',
    ]

    for i, store in enumerate(stores):
        Contact.objects.create(
            store=store,
            contact_name=contacts_data[i]['name'],
            contact_number=contacts_data[i]['phone']
        )
        Address.objects.create(
            store=store,
            address_name=addresses_data[i]
        )

    print("  ✓ Контакты и адреса созданы")


def create_menus_and_products(stores):
    """Создание меню и продуктов"""
    print("\nСоздание меню и продуктов...")

    # Меню для каждого магазина
    menu_products = {
        'Burger House': {
            'menu': 'Основное меню',
            'products': [
                {'name': 'Классический Бургер',
                 'desc': 'Сочная котлета из говядины, салат, помидор, сыр чеддер, фирменный соус', 'price': 320},
                {'name': 'Чизбургер Делюкс', 'desc': 'Двойная котлета, двойной сыр, бекон, карамелизированный лук',
                 'price': 450},
                {'name': 'Куриный Бургер', 'desc': 'Хрустящая куриная котлета в панировке, соус цезарь, листья салата',
                 'price': 290},
                {'name': 'Картофель фри большой', 'desc': 'Золотистый картофель фри с кетчупом', 'price': 150},
                {'name': 'Наггетсы (8 шт)', 'desc': 'Куриные наггетсы с соусом на выбор', 'price': 220},
                {'name': 'Кока-Кола 0.5л', 'desc': 'Освежающий напиток', 'price': 80},
            ]
        },
        'Ала-Too Манты': {
            'menu': 'Традиционные блюда',
            'products': [
                {'name': 'Манты классические', 'desc': 'Сочные манты с мясом и луком (6 шт)', 'price': 280},
                {'name': 'Манты с тыквой', 'desc': 'Вегетарианские манты (6 шт)', 'price': 230},
                {'name': 'Самса с мясом', 'desc': 'Слоеная самса с бараниной (2 шт)', 'price': 150},
                {'name': 'Лагман', 'desc': 'Традиционное блюдо с домашней лапшой и мясом', 'price': 320},
                {'name': 'Плов', 'desc': 'Настоящий узбекский плов с бараниной', 'price': 350},
                {'name': 'Чай зеленый', 'desc': 'Ароматный зеленый чай', 'price': 50},
            ]
        },
        'Coffee Dreams': {
            'menu': 'Напитки и закуски',
            'products': [
                {'name': 'Капучино', 'desc': 'Классический капучино на молоке', 'price': 180},
                {'name': 'Латте Карамель', 'desc': 'Латте с карамельным сиропом', 'price': 200},
                {'name': 'Американо', 'desc': 'Крепкий черный кофе', 'price': 140},
                {'name': 'Круассан', 'desc': 'Свежий французский круассан', 'price': 120},
                {'name': 'Чизкейк Нью-Йорк', 'desc': 'Классический американский чизкейк', 'price': 280},
                {'name': 'Сэндвич с курицей', 'desc': 'Сэндвич с куриным филе и овощами', 'price': 250},
            ]
        },
        'Pizza Napoli': {
            'menu': 'Пиццы',
            'products': [
                {'name': 'Маргарита', 'desc': 'Томатный соус, моцарелла, базилик (30см)', 'price': 420},
                {'name': 'Пепперони', 'desc': 'Томатный соус, моцарелла, пепперони (30см)', 'price': 480},
                {'name': 'Четыре сыра', 'desc': 'Сливочный соус, 4 вида сыра (30см)', 'price': 520},
                {'name': 'Карбонара', 'desc': 'Сливочный соус, бекон, яйцо, пармезан (30см)', 'price': 490},
                {'name': 'Вегетарианская', 'desc': 'Томатный соус, овощи гриль, моцарелла (30см)', 'price': 400},
                {'name': 'Кальцоне', 'desc': 'Закрытая пицца с ветчиной и грибами', 'price': 380},
            ]
        },
        'Народный Супермаркет': {
            'menu': 'Продукты',
            'products': [
                {'name': 'Молоко "Ак-Суу" 1л', 'desc': 'Свежее пастеризованное молоко 3.2%', 'price': 70},
                {'name': 'Хлеб "Ала-Тоо"', 'desc': 'Белый хлеб 400г', 'price': 35},
                {'name': 'Яйца куриные С1', 'desc': 'Десяток свежих яиц', 'price': 110},
                {'name': 'Сыр "Российский"', 'desc': 'Твердый сыр 250г', 'price': 180},
                {'name': 'Курица охлажденная', 'desc': 'Целая тушка 1.5кг', 'price': 320},
                {'name': 'Яблоки красные', 'desc': 'Свежие яблоки 1кг', 'price': 95},
            ]
        },
        'Фармация Здоровье': {
            'menu': 'Медикаменты',
            'products': [
                {'name': 'Парацетамол', 'desc': 'Жаропонижающее средство, 20 таб', 'price': 45},
                {'name': 'Нурофен', 'desc': 'Обезболивающее, 12 таб', 'price': 180},
                {'name': 'Витамин C', 'desc': 'Аскорбиновая кислота, 30 таб', 'price': 120},
                {'name': 'Мазь "Звездочка"', 'desc': 'Согревающая мазь, 10г', 'price': 85},
                {'name': 'Бинт медицинский', 'desc': 'Стерильный бинт 5м', 'price': 35},
                {'name': 'Термометр электронный', 'desc': 'Цифровой термометр', 'price': 350},
            ]
        },
        'Sweet Paradise': {
            'menu': 'Десерты',
            'products': [
                {'name': 'Торт "Наполеон"', 'desc': 'Классический слоеный торт, 1 кусок', 'price': 180},
                {'name': 'Торт "Прага"', 'desc': 'Шоколадный торт с кремом, 1 кусок', 'price': 200},
                {'name': 'Эклеры (3 шт)', 'desc': 'Заварные пирожные с кремом', 'price': 210},
                {'name': 'Макаруны (5 шт)', 'desc': 'Французские миндальные печенья', 'price': 280},
                {'name': 'Капкейк Ред Вельвет', 'desc': 'Красный бархатный капкейк', 'price': 150},
                {'name': 'Тирамису', 'desc': 'Итальянский десерт с маскарпоне', 'price': 320},
            ]
        },
    }

    for store in stores:
        if store.store_name in menu_products:
            menu_data = menu_products[store.store_name]
            menu = StoreMenu.objects.create(
                store=store,
                menu_name=menu_data['menu']
            )

            for prod in menu_data['products']:
                Product.objects.create(
                    store_menu=menu,
                    product_name=prod['name'],
                    product_image=f'product_photos/{prod["name"].lower().replace(" ", "_")}.jpg',
                    product_descriptions=prod['desc'],
                    price=prod['price'],
                    quantity=random.randint(10, 50)
                )

            print(f"  ✓ {store.store_name}: {len(menu_data['products'])} товаров")


def create_orders(clients, couriers, products):
    """Создание заказов"""
    print("\nСоздание заказов...")

    statuses = ['pending', 'delivered', 'delivered', 'delivered', 'pending', 'canceled']
    addresses = [
        'мкр. Джал, 15/3, кв. 45',
        'ул. Ибраимова, 102, офис 12',
        'мкр. Аламедин-1, 8/2, кв. 78',
        'ул. Чуй, 234, подъезд 3',
        'мкр. Асанбай, 19/1, кв. 23',
        'пр. Манас, 56, кв. 91',
    ]

    all_products = list(products)

    for i in range(6):
        order = Order.objects.create(
            client=clients[i % len(clients)],
            products=random.choice(all_products),
            status=statuses[i],
            delivery_address=addresses[i],
            courier=couriers[i % len(couriers)],
            created_at=datetime.now() - timedelta(days=random.randint(0, 30))
        )
        print(f"  ✓ Заказ #{order.id} - {order.status}")

    return Order.objects.all()


def create_courier_products(couriers, orders):
    """Создание записей курьеров"""
    print("\nСоздание записей курьеров...")

    for i, courier in enumerate(couriers):
        pending_orders = [o for o in orders if o.status == 'pending']
        if pending_orders and i < len(pending_orders):
            CourierProduct.objects.create(
                user=courier,
                current_orders=pending_orders[i],
                courier_status='busy'
            )
            print(f"  ✓ {courier.first_name} - занят")
        else:
            first_order = orders[0] if orders else None
            if first_order:
                CourierProduct.objects.create(
                    user=courier,
                    current_orders=first_order,
                    courier_status='available'
                )
                print(f"  ✓ {courier.first_name} - свободен")


def create_reviews(clients, stores, couriers):
    """Создание отзывов"""
    print("\nСоздание отзывов...")

    reviews_data = [
        {'rating': 5, 'text': 'Отличный сервис! Доставка быстрая, еда вкусная и горячая. Обязательно закажу еще!'},
        {'rating': 4, 'text': 'Все понравилось, но немного задержали доставку. В остальном все супер!'},
        {'rating': 5, 'text': 'Курьер очень вежливый, заказ привез аккуратно упакованным. Рекомендую!'},
        {'rating': 3, 'text': 'Нормально, но ожидал большего. Порции могли бы быть побольше.'},
        {'rating': 5, 'text': 'Восхитительно! Лучшая пицца в городе, буду заказывать постоянно!'},
        {'rating': 4, 'text': 'Хорошее качество продуктов, свежие и вкусные. Спасибо!'},
    ]

    for i, review_data in enumerate(reviews_data):
        # Отзыв на магазин
        Review.objects.create(
            client=clients[i % len(clients)],
            store=stores[i % len(stores)].owner,
            rating=review_data['rating'],
            text=review_data['text']
        )

        # Каждый второй отзыв также на курьера
        if i % 2 == 0 and couriers:
            Review.objects.create(
                client=clients[i % len(clients)],
                courier=couriers[i % len(couriers)],
                rating=review_data['rating'],
                text=f"Курьер: {review_data['text']}"
            )

    print(f"  ✓ Создано {len(reviews_data)} отзывов")


def main():
    """Главная функция"""
    print("\n" + "=" * 50)
    print("ЗАПОЛНЕНИЕ БАЗЫ ДАННЫХ GLOVO_APP")
    print("=" * 50 + "\n")

    # Очистка
    clear_data()

    # Создание данных
    users = create_users()
    clients = [u for u in users if u.role == 'client']
    owners = [u for u in users if u.role == 'owner']
    couriers = [u for u in users if u.role == 'courier']

    categories = create_categories()
    stores = create_stores(categories, owners)
    create_contacts_and_addresses(stores)
    create_menus_and_products(stores)

    all_products = Product.objects.all()
    orders = create_orders(clients, couriers, all_products)
    create_courier_products(couriers, orders)
    create_reviews(clients, stores, couriers)

    print("\n" + "=" * 50)
    print("✅ БАЗА ДАННЫХ УСПЕШНО ЗАПОЛНЕНА!")
    print("=" * 50)
    print(f"\nСоздано:")
    print(f"  • Пользователей: {UserProfile.objects.count()}")
    print(f"  • Категорий: {Category.objects.count()}")
    print(f"  • Магазинов: {Store.objects.count()}")
    print(f"  • Продуктов: {Product.objects.count()}")
    print(f"  • Заказов: {Order.objects.count()}")
    print(f"  • Отзывов: {Review.objects.count()}")
    print("\n")


if __name__ == '__main__':
    main()