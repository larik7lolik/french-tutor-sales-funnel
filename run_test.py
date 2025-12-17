#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Быстрый запуск тестовой рассылки"""

import sys
import asyncio
from telegram_sender_fixed import TelegramCampaignSender
from dotenv import load_dotenv
import os

load_dotenv()
TELEGRAM_BOT_TOKEN = os.getenv('TELEGRAM_BOT_TOKEN')

async def run_test():
    """Запуск тестовой рассылки"""
    print("\n" + "="*60)
    print("[TEST] Запуск тестовой рассылки...")
    print("="*60 + "\n")
    
    try:
        sender = TelegramCampaignSender(TELEGRAM_BOT_TOKEN)
        users = sender.load_users('users.csv')
        
        if not users:
            print("[ERROR] Нет пользователей!")
            return
        
        print(f"[INFO] Будет отправлено {users[0].get('name', '')} {users[0].get('surname', '')}")
        print(f"[INFO] Telegram ID: {users[0].get('telegram_id', '')}\n")
        
        # Запуск тестовой рассылки только для первого пользователя
        await sender.run_campaign([users[0]], ab_strategy='random')
        
    except Exception as e:
        print(f"[ERROR] Ошибка: {e}")
        import traceback
        traceback.print_exc()

if __name__ == '__main__':
    asyncio.run(run_test())

