#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Тестовый скрипт для проверки подключения к Telegram боту
"""

import os
import asyncio
from dotenv import load_dotenv
from telegram import Bot
from colorama import Fore, Style, init

init(autoreset=True)
load_dotenv()

async def test_bot():
    """Тест подключения к боту"""
    print(f"\n{Fore.CYAN}{'='*60}{Style.RESET_ALL}")
    print(f"{Fore.GREEN}[TEST] Тест подключения к Telegram боту{Style.RESET_ALL}")
    print(f"{Fore.CYAN}{'='*60}{Style.RESET_ALL}\n")
    
    token = os.getenv('TELEGRAM_BOT_TOKEN')
    
    if not token or token == 'your_bot_token_here':
        print(f"{Fore.RED}❌ Токен не установлен в .env файле{Style.RESET_ALL}\n")
        return
    
    try:
        print(f"{Fore.CYAN}[...] Подключение к боту...{Style.RESET_ALL}")
        bot = Bot(token=token)
        
        print(f"{Fore.CYAN}[...] Получение информации о боте...{Style.RESET_ALL}")
        me = await bot.get_me()
        
        print(f"\n{Fore.GREEN}[OK] Подключение успешно!{Style.RESET_ALL}\n")
        print(f"{Fore.CYAN}Информация о боте:{Style.RESET_ALL}")
        print(f"  [BOT] Имя: {me.first_name}")
        print(f"  [ID] Username: @{me.username}")
        print(f"  [ID] ID: {me.id}")
        print(f"  [OK] Это бот: {me.is_bot}")
        
        print(f"\n{Fore.GREEN}[SUCCESS] Бот готов к работе!{Style.RESET_ALL}")
        print(f"\n{Fore.YELLOW}Следующий шаг:{Style.RESET_ALL}")
        print(f"  Запустите: python bot_register.py")
        print(f"  Затем попросите учеников написать боту /start\n")
        
        await bot.close()
        
    except Exception as e:
        print(f"\n{Fore.RED}[ERROR] Ошибка подключения: {e}{Style.RESET_ALL}\n")
        print(f"{Fore.YELLOW}Проверьте:{Style.RESET_ALL}")
        print(f"  1. Правильность токена в .env")
        print(f"  2. Подключение к интернету")
        print(f"  3. Токен получен у @BotFather\n")
        try:
            await bot.close()
        except:
            pass

if __name__ == '__main__':
    asyncio.run(test_bot())

