#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Telegram бот для регистрации пользователей
Пользователи должны запустить бота командой /start, чтобы получать рассылки
"""

import os
import csv
from datetime import datetime
from pathlib import Path

from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes
from dotenv import load_dotenv
from colorama import Fore, Style, init

# Инициализация
init(autoreset=True)
load_dotenv()

# Конфигурация
TELEGRAM_BOT_TOKEN = os.getenv('TELEGRAM_BOT_TOKEN')
USERS_CSV = 'users.csv'
REGISTERED_USERS_FILE = 'registered_users.txt'


def log(message: str, level: str = 'info'):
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


def load_registered_users():
    """Загрузка списка зарегистрированных пользователей"""
    if Path(REGISTERED_USERS_FILE).exists():
        with open(REGISTERED_USERS_FILE, 'r', encoding='utf-8') as f:
            return set(line.strip() for line in f if line.strip())
    return set()


def save_registered_user(chat_id: str, username: str = None):
    """Сохранение зарегистрированного пользователя"""
    with open(REGISTERED_USERS_FILE, 'a', encoding='utf-8') as f:
        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        f.write(f"{chat_id}|{username or 'unknown'}|{timestamp}\n")


def find_user_in_csv(chat_id: str):
    """Поиск пользователя в CSV по chat_id"""
    try:
        with open(USERS_CSV, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                telegram_id = row.get('telegram_id', '').lstrip('@')
                if telegram_id == chat_id or f"@{telegram_id}" == chat_id:
                    return row
    except FileNotFoundError:
        return None
    return None


async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Обработчик команды /start"""
    user = update.effective_user
    chat_id = str(user.id)
    username = user.username or user.first_name or 'Неизвестный'
    
    log(f"[USER] /start от пользователя: {username} (ID: {chat_id})", 'info')
    
    # Проверяем, есть ли пользователь в CSV
    user_data = find_user_in_csv(chat_id)
    
    if user_data:
        # Пользователь найден в базе
        name = user_data.get('name', 'Друг')
        surname = user_data.get('surname', '')
        
        welcome_message = (
            f"🇫🇷 Здравствуйте, {name} {surname}!\n\n"
            f"Добро пожаловать! Вы успешно зарегистрированы.\n\n"
            f"Скоро вы начнете получать персонализированные материалы "
            f"по изучению французского языка.\n\n"
            f"📚 Ваш текущий уровень: {user_data.get('current_level', 'не указан')}\n"
            f"🎯 Цель обучения: {user_data.get('learning_objective', 'не указана')}\n\n"
            f"Если у вас есть вопросы, напишите мне!"
        )
        
        await update.message.reply_text(welcome_message)
        
        # Сохраняем регистрацию
        save_registered_user(chat_id, username)
        log(f"[OK] Пользователь {name} {surname} зарегистрирован", 'success')
    
    else:
        # Пользователь не найден в базе
        not_found_message = (
            f"👋 Здравствуйте, {username}!\n\n"
            f"К сожалению, вас нет в списке учеников.\n\n"
            f"Если вы хотите записаться на занятия по французскому языку, "
            f"свяжитесь со мной:\n\n"
            f"📱 Телефон: +7 (999) 123-45-67\n"
            f"📧 Email: tutor@example.com\n\n"
            f"Ваш Telegram ID для связи: {chat_id}"
        )
        
        await update.message.reply_text(not_found_message)
        log(f"[WARN] Незарегистрированный пользователь: {username} (ID: {chat_id})", 'warning')


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Обработчик команды /help"""
    help_text = (
        "🇫🇷 *Бот репетитора французского языка*\n\n"
        "*Доступные команды:*\n"
        "/start - Регистрация в системе\n"
        "/help - Справка\n"
        "/status - Проверить статус регистрации\n\n"
        "После регистрации вы будете получать персонализированные "
        "материалы для изучения французского языка."
    )
    
    await update.message.reply_text(help_text, parse_mode='Markdown')


async def status_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Проверка статуса регистрации"""
    user = update.effective_user
    chat_id = str(user.id)
    
    registered_users = load_registered_users()
    is_registered = any(chat_id in line for line in registered_users)
    
    user_data = find_user_in_csv(chat_id)
    
    if is_registered and user_data:
        status_text = (
            f"✅ *Статус: Зарегистрирован*\n\n"
            f"Имя: {user_data.get('name', '')} {user_data.get('surname', '')}\n"
            f"Уровень: {user_data.get('current_level', 'не указан')}\n"
            f"Цель: {user_data.get('learning_objective', 'не указана')}\n\n"
            f"Вы будете получать рассылки."
        )
    else:
        status_text = (
            f"❌ *Статус: Не зарегистрирован*\n\n"
            f"Используйте команду /start для регистрации."
        )
    
    await update.message.reply_text(status_text, parse_mode='Markdown')


def main():
    """Запуск бота"""
    print(f"\n{Fore.CYAN}{'='*60}{Style.RESET_ALL}")
    print(f"{Fore.GREEN}[BOT] TELEGRAM БОТ - Регистрация пользователей{Style.RESET_ALL}")
    print(f"{Fore.GREEN}      Репетитор французского языка{Style.RESET_ALL}")
    print(f"{Fore.CYAN}{'='*60}{Style.RESET_ALL}\n")
    
    if not TELEGRAM_BOT_TOKEN or TELEGRAM_BOT_TOKEN == 'your_bot_token_here':
        print(f"{Fore.RED}[ERROR] Токен Telegram бота не установлен!{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}Создайте .env файл и укажите TELEGRAM_BOT_TOKEN{Style.RESET_ALL}\n")
        return
    
    log("[START] Запуск бота...", 'info')
    
    # Создаем приложение
    application = Application.builder().token(TELEGRAM_BOT_TOKEN).build()
    
    # Регистрируем обработчики команд
    application.add_handler(CommandHandler("start", start_command))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CommandHandler("status", status_command))
    
    log("[OK] Бот запущен и готов к работе!", 'success')
    log("[INFO] Пользователи могут написать боту /start для регистрации", 'info')
    log("[STOP] Для остановки нажмите Ctrl+C\n", 'info')
    
    # Запускаем бота
    application.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n{Fore.YELLOW}[STOP] Бот остановлен{Style.RESET_ALL}\n")
    except Exception as e:
        print(f"{Fore.RED}[ERROR] Критическая ошибка: {e}{Style.RESET_ALL}\n")

