#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Telegram рассылка персонализированных HTML-шаблонов
Автоматическая воронка продаж для репетитора французского языка
"""

import os
import csv
import time
import asyncio
import random
from pathlib import Path
from datetime import datetime
from typing import List, Dict

from telegram import Bot, InputFile
from telegram.error import TelegramError
from dotenv import load_dotenv
from html2image import Html2Image
from colorama import Fore, Style, init

# Инициализация colorama для цветного вывода в консоль
init(autoreset=True)

# Загрузка переменных окружения
load_dotenv()

# Конфигурация
TELEGRAM_BOT_TOKEN = os.getenv('TELEGRAM_BOT_TOKEN')
MESSAGE_DELAY = int(os.getenv('MESSAGE_DELAY', 5))
USER_DELAY = int(os.getenv('USER_DELAY', 2))
DEBUG_MODE = os.getenv('DEBUG_MODE', 'True') == 'True'

# Папки проекта
TEMPLATES_DIR = Path('.')
OUTPUT_DIR = Path('generated_images')
OUTPUT_DIR.mkdir(exist_ok=True)

# Список шаблонов для каждого этапа
STAGES = {
    'interest': ['interest/template1.html', 'interest/template2.html', 'interest/template3.html'],
    'solution': ['solution/template1.html', 'solution/template2.html', 'solution/template3.html'],
    'deadline': ['deadline/template1.html', 'deadline/template2.html', 'deadline/template3.html'],
}


class TelegramCampaignSender:
    """Класс для отправки воронки продаж через Telegram"""
    
    def __init__(self, bot_token: str):
        """Инициализация отправителя"""
        if not bot_token or bot_token == 'your_bot_token_here':
            raise ValueError(
                "❌ Токен Telegram бота не установлен!\n"
                "Создайте .env файл и укажите TELEGRAM_BOT_TOKEN"
            )
        
        self.bot = Bot(token=bot_token)
        self.hti = Html2Image(output_path=str(OUTPUT_DIR))
        self.stats = {
            'sent': 0,
            'failed': 0,
            'total': 0
        }
    
    def log(self, message: str, level: str = 'info'):
        """Красивое логирование"""
        timestamp = datetime.now().strftime('%H:%M:%S')
        colors = {
            'info': Fore.CYAN,
            'success': Fore.GREEN,
            'warning': Fore.YELLOW,
            'error': Fore.RED,
        }
        color = colors.get(level, Fore.WHITE)
        print(f"{color}[{timestamp}] {message}{Style.RESET_ALL}")
    
    def load_users(self, csv_path: str = 'users.csv') -> List[Dict]:
        """Загрузка пользователей из CSV"""
        users = []
        try:
            with open(csv_path, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    users.append(row)
            self.log(f"✅ Загружено {len(users)} пользователей из {csv_path}", 'success')
            return users
        except FileNotFoundError:
            self.log(f"❌ Файл {csv_path} не найден!", 'error')
            return []
    
    def personalize_template(self, template_path: str, user_data: Dict) -> str:
        """Персонализация HTML шаблона"""
        try:
            with open(template_path, 'r', encoding='utf-8') as f:
                template = f.read()
            
            # Замена переменных
            for key, value in user_data.items():
                placeholder = f'{{{{{key}}}}}'
                template = template.replace(placeholder, str(value))
            
            return template
        except FileNotFoundError:
            self.log(f"❌ Шаблон {template_path} не найден!", 'error')
            return ""
    
    def html_to_image(self, html_content: str, output_name: str) -> Path:
        """Конвертация HTML в изображение"""
        try:
            # Сохраняем HTML во временный файл
            temp_html = OUTPUT_DIR / f"temp_{output_name}.html"
            with open(temp_html, 'w', encoding='utf-8') as f:
                f.write(html_content)
            
            # Конвертируем в изображение
            image_name = f"{output_name}.png"
            self.hti.screenshot(
                html_file=str(temp_html),
                save_as=image_name,
                size=(800, 1200)
            )
            
            # Удаляем временный HTML
            temp_html.unlink()
            
            image_path = OUTPUT_DIR / image_name
            if image_path.exists():
                self.log(f"🖼️  Создано изображение: {image_name}", 'info')
                return image_path
            else:
                self.log(f"❌ Не удалось создать изображение: {image_name}", 'error')
                return None
        except Exception as e:
            self.log(f"❌ Ошибка конвертации HTML в изображение: {e}", 'error')
            return None
    
    async def send_image(self, chat_id: str, image_path: Path, caption: str = ""):
        """Отправка изображения через Telegram"""
        try:
            # Убираем @ из начала telegram_id, если он есть
            chat_id_clean = chat_id.lstrip('@')
            
            with open(image_path, 'rb') as photo:
                await self.bot.send_photo(
                    chat_id=chat_id_clean,
                    photo=photo,
                    caption=caption
                )
            self.stats['sent'] += 1
            self.log(f"✅ Отправлено: {image_path.name} → {chat_id}", 'success')
            return True
        except TelegramError as e:
            self.stats['failed'] += 1
            self.log(f"❌ Ошибка отправки {chat_id}: {e}", 'error')
            return False
    
    def select_templates(self, strategy: str = 'random') -> Dict[str, str]:
        """
        Выбор шаблонов для отправки (A/B тестирование)
        
        Args:
            strategy: 'random' - случайный выбор, 'sequential' - последовательный
        
        Returns:
            Словарь с выбранными шаблонами для каждого этапа
        """
        selected = {}
        
        if strategy == 'random':
            for stage, templates in STAGES.items():
                selected[stage] = random.choice(templates)
        elif strategy == 'sequential':
            # Всегда template1 (можно изменить логику)
            for stage in STAGES.keys():
                selected[stage] = f"{stage}/template1.html"
        
        return selected
    
    async def send_campaign(self, user: Dict, templates: Dict[str, str]):
        """
        Отправка полной воронки продаж одному пользователю
        
        Args:
            user: Данные пользователя из CSV
            templates: Выбранные шаблоны для каждого этапа
        """
        telegram_id = user.get('telegram_id', '')
        user_name = f"{user.get('name', '')} {user.get('surname', '')}"
        
        if not telegram_id:
            self.log(f"⚠️  У пользователя {user_name} нет telegram_id", 'warning')
            return
        
        self.log(f"\n{'='*60}", 'info')
        self.log(f"📤 Начало рассылки для: {user_name} ({telegram_id})", 'info')
        self.log(f"{'='*60}", 'info')
        
        # Этапы воронки
        stages_order = ['interest', 'solution', 'deadline']
        stage_names = {
            'interest': '1️⃣  Interest (Вовлечение)',
            'solution': '2️⃣  Solution (Решение)',
            'deadline': '3️⃣  Deadline (Срочность)'
        }
        
        for i, stage in enumerate(stages_order, 1):
            template_path = templates[stage]
            stage_name = stage_names[stage]
            
            self.log(f"\n{stage_name}", 'info')
            self.log(f"📄 Шаблон: {template_path}", 'info')
            
            # Персонализация шаблона
            html_content = self.personalize_template(template_path, user)
            if not html_content:
                continue
            
            # Конвертация в изображение
            image_name = f"{user.get('name', 'user')}_{stage}_{int(time.time())}"
            image_path = self.html_to_image(html_content, image_name)
            if not image_path:
                continue
            
            # Отправка
            caption = f"🇫🇷 {stage_name}\n\nДля вас, {user.get('name', '')}!"
            success = await self.send_image(telegram_id, image_path, caption)
            
            if success:
                # Пауза между этапами (кроме последнего)
                if i < len(stages_order):
                    delay = MESSAGE_DELAY if not DEBUG_MODE else 3
                    self.log(f"⏳ Пауза {delay} сек. до следующего этапа...", 'info')
                    await asyncio.sleep(delay)
            else:
                self.log(f"⚠️  Прерывание рассылки для {user_name}", 'warning')
                break
        
        self.log(f"\n✅ Рассылка для {user_name} завершена\n", 'success')
    
    async def run_campaign(self, users: List[Dict], ab_strategy: str = 'random'):
        """
        Запуск кампании для всех пользователей
        
        Args:
            users: Список пользователей
            ab_strategy: Стратегия A/B тестирования ('random' или 'sequential')
        """
        self.stats['total'] = len(users) * 3  # 3 сообщения на пользователя
        
        self.log("\n" + "="*60, 'info')
        self.log("🚀 ЗАПУСК TELEGRAM КАМПАНИИ", 'success')
        self.log("="*60, 'info')
        self.log(f"👥 Пользователей: {len(users)}", 'info')
        self.log(f"📧 Сообщений: {self.stats['total']}", 'info')
        self.log(f"⏱️  Пауза между сообщениями: {MESSAGE_DELAY} сек.", 'info')
        self.log(f"🎲 A/B стратегия: {ab_strategy}", 'info')
        self.log("="*60 + "\n", 'info')
        
        for idx, user in enumerate(users, 1):
            user_name = f"{user.get('name', '')} {user.get('surname', '')}"
            self.log(f"\n▶️  Пользователь {idx}/{len(users)}: {user_name}", 'info')
            
            # Выбираем шаблоны (A/B тестирование)
            templates = self.select_templates(ab_strategy)
            
            # Отправляем воронку
            await self.send_campaign(user, templates)
            
            # Пауза между пользователями (кроме последнего)
            if idx < len(users):
                delay = USER_DELAY
                self.log(f"⏳ Пауза {delay} сек. до следующего пользователя...\n", 'info')
                await asyncio.sleep(delay)
        
        # Итоговая статистика
        self.print_stats()
    
    def print_stats(self):
        """Вывод статистики рассылки"""
        self.log("\n" + "="*60, 'info')
        self.log("📊 СТАТИСТИКА РАССЫЛКИ", 'success')
        self.log("="*60, 'info')
        self.log(f"✅ Отправлено: {self.stats['sent']}", 'success')
        self.log(f"❌ Ошибок: {self.stats['failed']}", 'error' if self.stats['failed'] > 0 else 'info')
        self.log(f"📝 Всего: {self.stats['total']}", 'info')
        
        if self.stats['total'] > 0:
            success_rate = (self.stats['sent'] / self.stats['total']) * 100
            self.log(f"📈 Успешность: {success_rate:.1f}%", 'success')
        
        self.log("="*60 + "\n", 'info')


async def main():
    """Главная функция"""
    print(f"\n{Fore.CYAN}{'='*60}{Style.RESET_ALL}")
    print(f"{Fore.GREEN}🇫🇷 TELEGRAM РАССЫЛКА - Воронка продаж{Style.RESET_ALL}")
    print(f"{Fore.GREEN}   Репетитор французского языка{Style.RESET_ALL}")
    print(f"{Fore.CYAN}{'='*60}{Style.RESET_ALL}\n")
    
    # Проверка токена
    if not TELEGRAM_BOT_TOKEN or TELEGRAM_BOT_TOKEN == 'your_bot_token_here':
        print(f"{Fore.RED}❌ ОШИБКА: Токен Telegram бота не установлен!{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}Инструкция:{Style.RESET_ALL}")
        print(f"1. Скопируйте env.example в .env")
        print(f"2. Получите токен у @BotFather в Telegram")
        print(f"3. Вставьте токен в файл .env\n")
        return
    
    try:
        # Создаем отправителя
        sender = TelegramCampaignSender(TELEGRAM_BOT_TOKEN)
        
        # Загружаем пользователей
        users = sender.load_users('users.csv')
        if not users:
            print(f"{Fore.RED}❌ Нет пользователей для рассылки!{Style.RESET_ALL}\n")
            return
        
        # Меню выбора режима
        print(f"\n{Fore.CYAN}Выберите режим рассылки:{Style.RESET_ALL}")
        print(f"1. 🎲 Случайные шаблоны (A/B тестирование)")
        print(f"2. 📋 Последовательные шаблоны (template1 для всех)")
        print(f"3. 🧪 Тестовая отправка (только первому пользователю)")
        print(f"4. ❌ Выход")
        
        choice = input(f"\n{Fore.YELLOW}Ваш выбор (1-4): {Style.RESET_ALL}").strip()
        
        if choice == '1':
            await sender.run_campaign(users, ab_strategy='random')
        elif choice == '2':
            await sender.run_campaign(users, ab_strategy='sequential')
        elif choice == '3':
            sender.log("🧪 Тестовый режим: отправка только первому пользователю", 'warning')
            await sender.run_campaign([users[0]], ab_strategy='random')
        elif choice == '4':
            print(f"{Fore.CYAN}До свидания!{Style.RESET_ALL}\n")
        else:
            print(f"{Fore.RED}❌ Неверный выбор{Style.RESET_ALL}\n")
    
    except Exception as e:
        print(f"{Fore.RED}❌ Критическая ошибка: {e}{Style.RESET_ALL}\n")
        import traceback
        traceback.print_exc()


if __name__ == '__main__':
    asyncio.run(main())

