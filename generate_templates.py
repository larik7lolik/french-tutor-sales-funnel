#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Скрипт для генерации персонализированных HTML шаблонов из CSV данных
"""

import csv
import os
from pathlib import Path


def load_template(template_path):
    """Загружает HTML шаблон из файла"""
    with open(template_path, 'r', encoding='utf-8') as f:
        return f.read()


def personalize_template(template, user_data):
    """Заменяет переменные {{variable}} в шаблоне на данные пользователя"""
    personalized = template
    for key, value in user_data.items():
        placeholder = f'{{{{{key}}}}}'
        personalized = personalized.replace(placeholder, str(value))
    return personalized


def load_users(csv_path):
    """Загружает данные пользователей из CSV файла"""
    users = []
    with open(csv_path, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            users.append(row)
    return users


def generate_all_templates():
    """Генерирует персонализированные шаблоны для всех пользователей"""
    
    # Создаем папку для результатов
    output_dir = Path('generated')
    output_dir.mkdir(exist_ok=True)
    
    # Загружаем данные пользователей
    users = load_users('users.csv')
    
    # Список всех шаблонов
    template_paths = [
        'interest/template1.html',
        'interest/template2.html',
        'interest/template3.html',
        'solution/template1.html',
        'solution/template2.html',
        'solution/template3.html',
        'deadline/template1.html',
        'deadline/template2.html',
        'deadline/template3.html',
    ]
    
    # Генерируем шаблоны для каждого пользователя
    for user in users:
        user_name = f"{user['name']}_{user['surname']}"
        user_dir = output_dir / user_name
        user_dir.mkdir(exist_ok=True)
        
        print(f"\n📧 Генерация шаблонов для: {user['name']} {user['surname']}")
        print(f"   Статус: {user['status']}, {user['class_or_course']}")
        print(f"   Цель: {user['learning_objective']}")
        
        for template_path in template_paths:
            # Загружаем шаблон
            template = load_template(template_path)
            
            # Персонализируем
            personalized = personalize_template(template, user)
            
            # Сохраняем
            template_name = Path(template_path).name
            stage = Path(template_path).parent.name
            output_file = user_dir / f"{stage}_{template_name}"
            
            with open(output_file, 'w', encoding='utf-8') as f:
                f.write(personalized)
            
            print(f"   ✅ {stage}/{template_name}")
        
        print(f"   💾 Сохранено в: {user_dir}/")
    
    print(f"\n✨ Готово! Всего пользователей: {len(users)}")
    print(f"📁 Все файлы сохранены в папке: {output_dir.absolute()}/")


def generate_for_stage(stage_name, user_index=0):
    """
    Генерирует шаблоны для определенного этапа воронки для одного пользователя
    
    Args:
        stage_name: 'interest', 'solution' или 'deadline'
        user_index: индекс пользователя в CSV (по умолчанию 0 - первый)
    """
    # Загружаем пользователя
    users = load_users('users.csv')
    if user_index >= len(users):
        print(f"❌ Ошибка: пользователь с индексом {user_index} не найден")
        return
    
    user = users[user_index]
    
    # Создаем папку для результатов
    output_dir = Path('generated') / f"{user['name']}_{user['surname']}" / stage_name
    output_dir.mkdir(parents=True, exist_ok=True)
    
    print(f"\n📧 Генерация шаблонов этапа '{stage_name}' для:")
    print(f"   {user['name']} {user['surname']} ({user['status']}, {user['class_or_course']})")
    
    # Генерируем все 3 шаблона для этого этапа
    for i in range(1, 4):
        template_path = f"{stage_name}/template{i}.html"
        template = load_template(template_path)
        personalized = personalize_template(template, user)
        
        output_file = output_dir / f"template{i}.html"
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(personalized)
        
        print(f"   ✅ template{i}.html")
    
    print(f"   💾 Сохранено в: {output_dir}/")


if __name__ == '__main__':
    print("=" * 60)
    print("🇫🇷 Генератор персонализированных шаблонов")
    print("   Воронка продаж репетитора французского языка")
    print("=" * 60)
    
    # Проверяем наличие необходимых файлов
    if not os.path.exists('users.csv'):
        print("\n❌ Ошибка: файл users.csv не найден!")
        exit(1)
    
    print("\nВыберите режим работы:")
    print("1. Сгенерировать все шаблоны для всех пользователей")
    print("2. Сгенерировать шаблоны одного этапа для одного пользователя")
    print("3. Выход")
    
    choice = input("\nВаш выбор (1-3): ").strip()
    
    if choice == '1':
        generate_all_templates()
    elif choice == '2':
        print("\nВыберите этап:")
        print("1. Interest (вовлечение)")
        print("2. Solution (решение)")
        print("3. Deadline (срочность)")
        stage_choice = input("Этап (1-3): ").strip()
        
        stages = {'1': 'interest', '2': 'solution', '3': 'deadline'}
        if stage_choice not in stages:
            print("❌ Неверный выбор")
            exit(1)
        
        users = load_users('users.csv')
        print(f"\nДоступно пользователей: {len(users)}")
        for i, user in enumerate(users):
            print(f"{i}. {user['name']} {user['surname']} ({user['status']}, {user['class_or_course']})")
        
        user_idx = int(input("\nНомер пользователя: ").strip())
        generate_for_stage(stages[stage_choice], user_idx)
    else:
        print("До свидания!")

