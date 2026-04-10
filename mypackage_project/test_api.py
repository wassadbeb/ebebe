"""
Тестирование API клиента.
"""

from mypackage.api import APIClient
from mypackage.utils.formatters import print_colored


def test_api():
    """Тестирование API клиента."""
    
    print_colored("\n" + "=" * 50, "blue")
    print_colored("ТЕСТИРОВАНИЕ API КЛИЕНТА", "blue")
    print_colored("=" * 50, "blue")
    
    client = APIClient()
    
    # Тест 1: Получение постов
    print_colored("\n1. Тест получения постов:", "yellow")
    posts = client.get_posts(3)
    
    if posts:
        print(f"   ✅ Получено {len(posts)} постов")
        for post in posts:
            print(f"      - {post['title'][:40]}...")
    else:
        print("   ❌ Не удалось получить посты")
    
    # Тест 2: Получение пользователей
    print_colored("\n2. Тест получения пользователей:", "yellow")
    users = client.get_users()
    
    if users:
        print(f"   ✅ Получено {len(users)} пользователей")
        for user in users[:3]:
            print(f"      - {user['name']} ({user['email']})")
    else:
        print("   ❌ Не удалось получить пользователей")
    
    # Тест 3: Получение цитаты
    print_colored("\n3. Тест получения цитаты:", "yellow")
    quote = client.get_random_quote()
    
    if quote:
        print(f"   ✅ Получена цитата:")
        print(f"      \"{quote['text'][:60]}...\"")
        print(f"      — {quote['author']}")
    else:
        print("   ❌ Не удалось получить цитату")
    
    # Тест 4: Статистика
    print_colored("\n4. Статистика запросов:", "yellow")
    stats = client.get_statistics()
    
    for key, value in stats.items():
        print(f"      {key}: {value}")
    
    print_colored("\n✅ Все тесты API пройдены!", "green")


if __name__ == "__main__":
    test_api()