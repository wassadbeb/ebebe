"""
Главная программа для демонстрации работы с пакетом mypackage.
"""

import json
import os
from datetime import datetime

# Импортируем из нашего пакета
from mypackage import (
    Student,
    Group,
    APIClient,
    validate_email,
    validate_age,
    format_student_info,
    format_grades,
    format_group_report,
    print_colored
)


def demo_package_usage():
    """Демонстрация работы с пакетом mypackage."""
    
    print_colored("\n" + "=" * 60, "blue")
    print_colored("ДЕМОНСТРАЦИЯ РАБОТЫ ПАКЕТА mypackage", "blue")
    print_colored("=" * 60, "blue")
    
    # ========== 1. Создание студентов ==========
    print_colored("\n1. СОЗДАНИЕ СТУДЕНТОВ", "yellow")
    
    students_data = [
        ("Иван", "Петров", 19, "ivan.petrov@example.com"),
        ("Анна", "Сидорова", 20, "anna.s@example.com"),
        ("Петр", "Иванов", 18, "petr.ivanov"),
        ("Мария", "Кузнецова", 21, "maria@example.com"),
        ("Алексей", "Смирнов", 19, "alexey@domain.ru")
    ]
    
    students = []
    
    for first, last, age, email in students_data:
        # Валидируем данные
        valid, msg = validate_email(email)
        if not valid:
            print(f"⚠️ {msg} для {email}")
            email = None
        
        valid, msg = validate_age(age)
        if not valid:
            print(f"⚠️ {msg} для {first} {last}")
            age = 18  # Значение по умолчанию
        
        student = Student(first, last, age, email)
        students.append(student)
        print(f"✅ Создан: {student}")
    
    # ========== 2. Добавление оценок ==========
    print_colored("\n2. ДОБАВЛЕНИЕ ОЦЕНОК", "yellow")
    
    grades_data = [
        (0, 5, "Python"),
        (0, 4, "Математика"),
        (0, 5, "Физика"),
        (1, 5, "Python"),
        (1, 5, "Математика"),
        (1, 4, "Физика"),
        (2, 3, "Python"),
        (2, 4, "Математика"),
        (2, 3, "Физика"),
        (3, 5, "Python"),
        (3, 5, "Математика"),
        (3, 5, "Физика"),
        (4, 4, "Python"),
        (4, 4, "Математика"),
        (4, 5, "Физика")
    ]
    
    for student_idx, grade, subject in grades_data:
        if student_idx < len(students):
            students[student_idx].add_grade(grade, subject)
    
    # Показываем оценки студентов
    print_colored("\n📊 Итоговые оценки:", "cyan")
    for student in students:
        print(format_grades(student, show_all=True))
    
    # ========== 3. Создание группы ==========
    print_colored("\n3. СОЗДАНИЕ ГРУППЫ", "yellow")
    
    group = Group("ПИН-231", curator="Иванова М.А.")
    
    for student in students:
        group.add_student(student)
    
    # Выводим отчет по группе
    print(format_group_report(group))
    
    # ========== 4. Работа с внешним API ==========
    print_colored("\n4. РАБОТА С ВНЕШНИМ API", "yellow")
    
    client = APIClient()
    
    # Получаем посты
    print_colored("\n📡 Получение постов с API...", "blue")
    posts = client.get_posts(5)
    
    if posts:
        print_colored("\nПоследние посты:", "green")
        for i, post in enumerate(posts, 1):
            print(f"  {i}. {post['title'][:60]}...")
            print(f"     Автор ID: {post['userId']}")
        print()
    
    # Получаем цитату
    print_colored("💭 Получение случайной цитаты...", "blue")
    quote = client.get_random_quote()
    
    if quote:
        print_colored(f"\n\"{quote['text']}\"", "yellow")
        print_colored(f"    — {quote['author']}\n", "green")
    
    # ========== 5. Форматирование вывода ==========
    print_colored("\n5. ФОРМАТИРОВАНИЕ ВЫВОДА", "yellow")
    
    for student in students[:2]:  # Показываем первых двух студентов
        print(format_student_info(student))
    
    # ========== 6. Сохранение данных ==========
    print_colored("\n6. СОХРАНЕНИЕ ДАННЫХ", "yellow")
    
    # Создаем директорию data, если её нет
    os.makedirs("mypackage/data", exist_ok=True)
    
    # Сохраняем информацию о группе в JSON
    group_data = group.to_dict()
    
    with open("mypackage/data/group_data.json", "w", encoding="utf-8") as f:
        json.dump(group_data, f, ensure_ascii=False, indent=2)
    
    print_colored("✅ Данные группы сохранены в mypackage/data/group_data.json", "green")
    
    # Сохраняем информацию об API запросах
    api_stats = client.get_statistics()
    
    with open("mypackage/data/api_stats.json", "w", encoding="utf-8") as f:
        json.dump(api_stats, f, ensure_ascii=False, indent=2)
    
    print_colored("✅ Статистика API сохранена в mypackage/data/api_stats.json", "green")
    
    # ========== Итог ==========
    print_colored("\n" + "=" * 60, "blue")
    print_colored("РАБОТА ЗАВЕРШЕНА УСПЕШНО!", "green")
    print_colored("=" * 60, "blue")
    
    print(f"\n📊 Статистика:")
    print(f"   • Всего студентов: {len(students)}")
    print(f"   • Средний балл группы: {group.get_group_average():.2f}")
    print(f"   • Всего API запросов: {api_stats['total_requests']}")
    print(f"   • Базовый URL API: {api_stats['base_url']}")


def interactive_mode():
    """Интерактивный режим работы."""
    
    print_colored("\n" + "=" * 50, "blue")
    print_colored("ИНТЕРАКТИВНЫЙ РЕЖИМ", "blue")
    print_colored("=" * 50, "blue")
    
    client = APIClient()
    
    while True:
        print("\nВыберите действие:")
        print("1. Получить посты")
        print("2. Получить пользователей")
        print("3. Получить случайную цитату")
        print("4. Показать статистику запросов")
        print("5. Создать тестового студента")
        print("0. Выход")
        
        choice = input("\nВаш выбор: ").strip()
        
        if choice == "0":
            print_colored("До свидания!", "green")
            break
        
        elif choice == "1":
            try:
                limit_input = input("Количество постов (по умолчанию 5): ").strip()
                limit = int(limit_input) if limit_input else 5
                posts = client.get_posts(limit)
                
                if posts:
                    print_colored(f"\n--- ПОСТЫ ({len(posts)}) ---", "yellow")
                    for post in posts:
                        print(f"\n📝 {post['title']}")
                        print(f"   {post['body'][:100]}...")
            except ValueError:
                print("❌ Некорректный ввод")
        
        elif choice == "2":
            users = client.get_users()
            
            if users:
                print_colored(f"\n--- ПОЛЬЗОВАТЕЛИ ({len(users)}) ---", "yellow")
                for user in users:
                    print(f"\n👤 {user['name']}")
                    print(f"   📧 {user['email']}")
                    print(f"   🏙️ {user['address']['city']}")
        
        elif choice == "3":
            quote = client.get_random_quote()
            
            if quote:
                print_colored(f"\n\"{quote['text']}\"", "yellow")
                print_colored(f"    — {quote['author']}\n", "green")
        
        elif choice == "4":
            stats = client.get_statistics()
            print_colored("\n--- СТАТИСТИКА ---", "yellow")
            for key, value in stats.items():
                print(f"   {key}: {value}")
        
        elif choice == "5":
            print_colored("\n--- СОЗДАНИЕ СТУДЕНТА ---", "yellow")
            name = input("Имя: ").strip()
            last_name = input("Фамилия: ").strip()
            
            try:
                age = int(input("Возраст: ").strip())
                email = input("Email: ").strip()
                
                student = Student(name, last_name, age, email if email else None)
                print_colored(f"\n✅ Создан студент: {student}", "green")
                print(format_student_info(student))
            except ValueError:
                print("❌ Некорректный возраст")
        
        else:
            print("❌ Неверный выбор. Попробуйте снова.")


def test_validators():
    """Тестирование функций валидации."""
    
    print_colored("\n" + "=" * 50, "blue")
    print_colored("ТЕСТИРОВАНИЕ ВАЛИДАТОРОВ", "blue")
    print_colored("=" * 50, "blue")
    
    from mypackage.utils.validators import validate_name, validate_grade
    
    print_colored("\n📧 Тестирование email:", "yellow")
    test_emails = [
        "user@example.com",
        "invalid.email",
        "name@domain.ru",
        "test@",
        "valid@co.uk"
    ]
    
    for email in test_emails:
        valid, msg = validate_email(email)
        status = "✅" if valid else "❌"
        print(f"   {status} {email:20} -> {msg}")
    
    print_colored("\n🎂 Тестирование возраста:", "yellow")
    test_ages = [15, 18, 25, 101, "twenty", 20]
    
    for age in test_ages:
        valid, msg = validate_age(age)
        status = "✅" if valid else "❌"
        print(f"   {status} {str(age):10} -> {msg}")
    
    print_colored("\n📊 Тестирование оценок:", "yellow")
    test_grades = [1, 2, 3, 4, 5, 6, "five"]
    
    for grade in test_grades:
        valid, msg = validate_grade(grade)
        status = "✅" if valid else "❌"
        print(f"   {status} {str(grade):10} -> {msg}")
    
    print_colored("\n👤 Тестирование имени:", "yellow")
    test_names = ["Ан", "Анна", "Anna123", "", None, "Анна-Мария"]
    
    for name in test_names:
        valid, msg = validate_name(name)
        status = "✅" if valid else "❌"
        print(f"   {status} {str(name):15} -> {msg}")


def main():
    """Главная функция программы."""
    
    print("""
╔══════════════════════════════════════════════════════════╗
║                                                          ║
║     ЛАБОРАТОРНАЯ РАБОТА: СОЗДАНИЕ ПАКЕТА И РАБОТА С API  ║
║                                                          ║
║     Пакет: mypackage                                     ║
║     Версия: 1.0.0                                       ║
║                                                          ║
╚══════════════════════════════════════════════════════════╝
    """)
    
    while True:
        print("\nВыберите режим работы:")
        print("1. Демонстрация пакета (создание студентов, группы, API)")
        print("2. Интерактивный режим (работа с API)")
        print("3. Тестирование валидаторов")
        print("0. Выход")
        
        choice = input("\nВаш выбор: ").strip()
        
        if choice == "0":
            print_colored("До свидания!", "green")
            break
        
        elif choice == "1":
            demo_package_usage()
        
        elif choice == "2":
            interactive_mode()
        
        elif choice == "3":
            test_validators()
        
        else:
            print("❌ Неверный выбор. Попробуйте снова.")


if __name__ == "__main__":
    main()