#!/bin/bash

echo "========================================"
echo "🇫🇷 Настройка проекта - Telegram рассылка"
echo "   Репетитор французского языка"
echo "========================================"
echo ""

# Проверка Python
if ! command -v python3 &> /dev/null; then
    echo "❌ Python3 не найден!"
    echo "Установите Python3:"
    echo "  Ubuntu/Debian: sudo apt install python3 python3-venv python3-pip"
    echo "  MacOS: brew install python3"
    exit 1
fi

echo "✅ Python найден"
python3 --version
echo ""

# Создание виртуального окружения
echo "📦 Создание виртуального окружения..."
if [ -d "venv" ]; then
    echo "⚠️  Папка venv уже существует"
    read -p "Пересоздать venv? (y/n): " recreate
    if [ "$recreate" = "y" ] || [ "$recreate" = "Y" ]; then
        echo "🗑️  Удаление старого venv..."
        rm -rf venv
        python3 -m venv venv
        echo "✅ Новое venv создано"
    fi
else
    python3 -m venv venv
    echo "✅ venv создано"
fi
echo ""

# Активация venv
echo "🔄 Активация venv..."
source venv/bin/activate
if [ $? -ne 0 ]; then
    echo "❌ Не удалось активировать venv"
    exit 1
fi
echo "✅ venv активировано"
echo ""

# Обновление pip
echo "📦 Обновление pip..."
python -m pip install --upgrade pip > /dev/null 2>&1
echo "✅ pip обновлен"
echo ""

# Установка зависимостей
echo "📦 Установка зависимостей..."
pip install -r requirements.txt
if [ $? -ne 0 ]; then
    echo "❌ Ошибка установки зависимостей"
    exit 1
fi
echo "✅ Все зависимости установлены"
echo ""

# Создание .env файла
if [ ! -f ".env" ]; then
    echo "📝 Создание .env файла..."
    cp env.example .env
    echo "✅ Файл .env создан"
    echo ""
    echo "⚠️  ВАЖНО: Отредактируйте .env и укажите ваш TELEGRAM_BOT_TOKEN"
    echo "   Получите токен у @BotFather в Telegram"
else
    echo "✅ Файл .env уже существует"
fi
echo ""

# Создание папок
mkdir -p generated_images
echo "✅ Папка generated_images создана"
echo ""

echo "========================================"
echo "✅ Установка завершена!"
echo "========================================"
echo ""
echo "📋 Следующие шаги:"
echo "1. Отредактируйте .env и добавьте токен бота"
echo "2. Запустите: python bot_register.py"
echo "3. Попросите учеников написать боту /start"
echo "4. Запустите: python telegram_sender.py"
echo ""
echo "📖 Полная инструкция: TELEGRAM_SETUP.md"
echo ""

