# 💻 Быстрые команды

## 📦 Установка

### Windows
```batch
setup_venv.bat
```

### Mac/Linux
```bash
chmod +x setup_venv.sh
./setup_venv.sh
```

---

## 🔧 Активация venv

### Windows
```batch
venv\Scripts\activate
```

### Mac/Linux
```bash
source venv/bin/activate
```

---

## 🧪 Тестирование

### Тест подключения к боту
```bash
python test_telegram.py
```

---

## 🤖 Запуск ботов

### Бот регистрации (первым делом)
```bash
python bot_register.py
```
**Важно:** Не закрывайте, пока все пользователи не напишут `/start`

### Рассылка (после регистрации)
```bash
python telegram_sender.py
```
Выберите режим:
- **1** - Случайные шаблоны (A/B тест)
- **2** - Последовательные шаблоны  
- **3** - Тестовая отправка (только первому)

---

## 🛠️ Управление пакетами

### Установка зависимостей
```bash
pip install -r requirements.txt
```

### Обновление всех пакетов
```bash
pip install --upgrade -r requirements.txt
```

### Проверка установленных пакетов
```bash
pip list
```

---

## 📝 Редактирование конфигурации

### Создать .env из примера
```bash
# Windows
copy env.example .env

# Mac/Linux
cp env.example .env
```

### Открыть .env для редактирования
```bash
# Windows
notepad .env

# Mac/Linux
nano .env
# или
vim .env
```

---

## 📊 Работа с CSV

### Редактировать users.csv
```bash
# Windows
notepad users.csv

# Mac/Linux
nano users.csv
```

### Проверить синтаксис CSV
```bash
python -c "import csv; list(csv.DictReader(open('users.csv', encoding='utf-8')))"
```

---

## 🗑️ Очистка

### Удалить generated_images
```bash
# Windows
rmdir /s /q generated_images
mkdir generated_images

# Mac/Linux
rm -rf generated_images
mkdir generated_images
```

### Удалить registered_users.txt
```bash
# Windows
del registered_users.txt

# Mac/Linux
rm registered_users.txt
```

### Удалить venv (полная переустановка)
```bash
# Windows
rmdir /s /q venv
setup_venv.bat

# Mac/Linux
rm -rf venv
./setup_venv.sh
```

---

## 🔍 Проверки

### Версия Python
```bash
python --version
```

### Проверить структуру проекта
```bash
# Windows
dir

# Mac/Linux
ls -la
```

### Проверить токен в .env
```bash
# Windows
type .env

# Mac/Linux
cat .env
```

---

## 📱 Telegram команды

### Для пользователей
```
/start   - Регистрация в системе
/help    - Справка
/status  - Проверить статус регистрации
```

### Для @BotFather
```
/newbot       - Создать нового бота
/token        - Получить токен бота
/setdescription - Установить описание
/setuserpic   - Загрузить аватар
```

---

## 🚨 Остановка процессов

### Остановить бота
```
Ctrl + C
```

### Деактивировать venv
```bash
deactivate
```

---

## 📋 Копирование файлов

### Резервная копия users.csv
```bash
# Windows
copy users.csv users.csv.backup

# Mac/Linux
cp users.csv users.csv.backup
```

### Восстановление из резервной копии
```bash
# Windows
copy users.csv.backup users.csv

# Mac/Linux
cp users.csv.backup users.csv
```

---

## 🔄 Обновление проекта

### Скачать последние изменения (если используется Git)
```bash
git pull
```

### Переустановить зависимости после обновления
```bash
pip install --upgrade -r requirements.txt
```

---

## 📊 Просмотр логов

### Последние сообщения бота (если логирование настроено)
```bash
# Windows
type bot.log

# Mac/Linux
tail -f bot.log
```

---

## 🎯 Быстрый тест всей системы

```bash
# 1. Активация
venv\Scripts\activate  # Windows
# source venv/bin/activate  # Mac/Linux

# 2. Тест подключения
python test_telegram.py

# 3. Регистрация (в отдельном окне)
python bot_register.py

# 4. Рассылка (после /start)
python telegram_sender.py
```

---

## 💡 Полезные комбинации

### Полная переустановка
```bash
# 1. Удалить старое окружение
rm -rf venv  # или rmdir /s /q venv

# 2. Создать новое
python -m venv venv

# 3. Активировать
source venv/bin/activate  # или venv\Scripts\activate

# 4. Установить зависимости
pip install -r requirements.txt
```

### Проверка перед рассылкой
```bash
# 1. Проверить токен
python test_telegram.py

# 2. Проверить CSV
cat users.csv  # или type users.csv

# 3. Проверить зарегистрированных
cat registered_users.txt  # или type registered_users.txt

# 4. Запустить тестовую рассылку
python telegram_sender.py  # выбрать режим 3
```

---

**Сохраните этот файл для быстрого доступа к командам!** 📌

