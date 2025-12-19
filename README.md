```markdown
# Контактное API

FastAPI-приложение для управления контактами с системой автоматического распределения операторов.

## 📋 Предварительные требования

- Python 3.11 или выше
- pip (менеджер пакетов Python)

## 🚀 Быстрый старт

### 1. Клонирование репозитория
```bash
git clone <https://github.com/Emin-07/test_task_mini-orm>
cd mini-orm_test
```

### 2. Создание виртуального окружения
```bash
python -m venv .venv
```

### 3. Активация виртуального окружения
```bash
# Linux/macOS
source .venv/bin/activate

# Windows (PowerShell)
.venv\Scripts\Activate.ps1

# Windows (Command Prompt)
.venv\Scripts\activate.bat
```

### 4. Установка зависимостей
```bash
pip install -r requirements.txt
```

### 5. Запуск приложения
```bash
# Способ 1: С авто-перезагрузкой при изменениях (рекомендуется для разработки)
uvicorn main:app --reload

# Способ 2: Без перезагрузки
uvicorn main:app

# Способ 3: Через Python скрипт
python main.py
```

Приложение будет доступно по адресу: [http://localhost:8000](http://localhost:8000)

## 📚 Документация API

После запуска приложения доступна автоматическая документация:

- **Swagger UI (интерактивная)**: [http://localhost:8000/docs](http://localhost:8000/docs)
- **ReDoc (альтернативная)**: [http://localhost:8000/redoc](http://localhost:8000/redoc)

## 🛠 Основные команды

### Обновление зависимостей
Если вы изменили файл `pyproject.toml`:
```bash
# Генерация requirements.txt
make requirements
```

### Создание виртуального окружения через Make (если есть Makefile)
```bash
make setup
```

Если у вас возникли вопросы или проблемы:
1. Ознакомьтесь с документацией API на [/docs](http://localhost:8000/docs)
2. Проверьте корректность установки зависимостей
3. Убедитесь, что виртуальное окружение активировано

## 🔮 Планы по развитию

В будущих версиях планируется:
- Добавление аутентификации и авторизации
- Контейнеризация с Docker
- Полное тестирование с pytest
- Миграции базы данных с Alembic
- Улучшение алгоритма распределения операторов
```
 