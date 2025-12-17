@echo off
chcp 65001 > nul
echo ========================================
echo 🇫🇷 Настройка проекта - Telegram рассылка
echo    Репетитор французского языка
echo ========================================
echo.

REM Проверка Python
python --version > nul 2>&1
if errorlevel 1 (
    echo ❌ Python не найден!
    echo Установите Python с https://www.python.org/downloads/
    pause
    exit /b 1
)

echo ✅ Python найден
python --version
echo.

REM Создание виртуального окружения
echo 📦 Создание виртуального окружения...
if exist venv (
    echo ⚠️  Папка venv уже существует
    set /p "recreate=Пересоздать venv? (y/n): "
    if /i "%recreate%"=="y" (
        echo 🗑️  Удаление старого venv...
        rmdir /s /q venv
        python -m venv venv
        echo ✅ Новое venv создано
    )
) else (
    python -m venv venv
    echo ✅ venv создано
)
echo.

REM Активация venv
echo 🔄 Активация venv...
call venv\Scripts\activate.bat
if errorlevel 1 (
    echo ❌ Не удалось активировать venv
    pause
    exit /b 1
)
echo ✅ venv активировано
echo.

REM Обновление pip
echo 📦 Обновление pip...
python -m pip install --upgrade pip > nul 2>&1
echo ✅ pip обновлен
echo.

REM Установка зависимостей
echo 📦 Установка зависимостей...
pip install -r requirements.txt
if errorlevel 1 (
    echo ❌ Ошибка установки зависимостей
    pause
    exit /b 1
)
echo ✅ Все зависимости установлены
echo.

REM Создание .env файла
if not exist .env (
    echo 📝 Создание .env файла...
    copy env.example .env > nul
    echo ✅ Файл .env создан
    echo.
    echo ⚠️  ВАЖНО: Отредактируйте .env и укажите ваш TELEGRAM_BOT_TOKEN
    echo    Получите токен у @BotFather в Telegram
) else (
    echo ✅ Файл .env уже существует
)
echo.

REM Создание папок
if not exist generated_images mkdir generated_images
echo ✅ Папка generated_images создана
echo.

echo ========================================
echo ✅ Установка завершена!
echo ========================================
echo.
echo 📋 Следующие шаги:
echo 1. Отредактируйте .env и добавьте токен бота
echo 2. Запустите: python bot_register.py
echo 3. Попросите учеников написать боту /start
echo 4. Запустите: python telegram_sender.py
echo.
echo 📖 Полная инструкция: TELEGRAM_SETUP.md
echo.
pause

