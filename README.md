# PC Configuration Management System

Веб-приложение для управления конфигурациями персональных компьютеров, компонентами и организационной структурой компании.

## 🔧 Функциональность

### Управление ПК и компонентами
- **Сборка ПК** - создание и управление конфигурациями компьютеров
- **Компоненты** - управление базой данных компонентов:
  - Процессоры (CPU)
  - Видеокарты (GPU)
  - Оперативная память (RAM)
  - Материнские платы (Motherboard)
  - Кулеры и системы охлаждения (Fan, Cooler)
  - Блоки питания (Power Unit)
  - Накопители (ROM)

### Управление организацией
- Сотрудники (Employee)
- Подразделения (Department)
- Филиалы (Branch)
- Офисы (Office)

### Система авторизации
- JWT-токены для аутентификации
- Роль-based access control (RBAC)
- Поддержка ролей: CHIEF и другие
- Защита всех маршрутов авторизацией

## 📋 Требования

- Python 3.8+
- PostgreSQL 12+
- Flask
- SQLAlchemy
- Flask-Migrate

## 🚀 Установка и запуск

### 1. Клонирование репозитория
```bash
git clone <repository-url>
cd kursovoi2025
```

### 2. Создание виртуального окружения
```bash
python -m venv venv
```

**Активация окружения:**
- Windows: `venv\Scripts\activate`
- Linux/macOS: `source venv/bin/activate`

### 3. Установка зависимостей
```bash
pip install -r requirements.txt
```

### 4. Настройка переменных окружения
Создайте файл `.env` в корневой директории:
```env
SECRET_KEY=your-secret-key-here
JWT_EXP_DELTA_SECONDS=3600
DATABASE_URL=postgresql+psycopg2://user:password@localhost:5432/dbname
```

**Примечание:** Текущая база данных PostgreSQL настроена в `config.py` для удаленного подключения.

### 5. Инициализация БД
```bash
# Создание миграций
flask db init

# Применение миграций
flask db upgrade
```

### 6. Запуск приложения
```bash
python run.py
```

Приложение откроется на `http://localhost:5000`

## 📁 Структура проекта

```
kursovoi2025/
├── app/
│   ├── __init__.py           # Инициализация Flask приложения
│   ├── models.py             # Модели БД
│   ├── schemas.py            # Схемы валидации
│   ├── utils.py              # Вспомогательные функции
│   ├── routes/               # API маршруты
│   │   ├── main.py          # Главная страница
│   │   ├── auth.py          # Авторизация
│   │   ├── assemble.py      # Сборка ПК
│   │   ├── pc.py            # Управление ПК
│   │   ├── employee.py      # Сотрудники
│   │   ├── branch.py        # Филиалы
│   │   ├── departament.py   # Подразделения
│   │   ├── office.py        # Офисы
│   │   ├── cpu.py           # Процессоры
│   │   ├── gpu.py           # Видеокарты
│   │   ├── ram.py           # Оперативная память
│   │   ├── motherboard.py   # Материнские платы
│   │   ├── cooler.py        # Кулеры
│   │   ├── fan.py           # Вентиляторы
│   │   ├── power_unit.py    # Блоки питания
│   │   └── rom.py           # Накопители
│   └── templates/            # HTML шаблоны
│       ├── base.html        # Базовый шаблон
│       ├── index.html       # Главная
│       ├── login.html       # Вход
│       ├── employee.html    # Сотрудники
│       ├── pc.html          # Просмотр ПК
│       ├── pc_create.html   # Создание ПК
│       ├── pc_replace.html  # Замена ПК
│       ├── pc_replace_report.html  # Отчет замены

│       └── add_assemble.html # Добавление сборки
├── config.py                # Конфигурация приложения
├── run.py                   # Точка входа
└── README.md               # Этот файл
```

## 🔐 Система авторизации

### Вход в систему
```
POST /api/login
Content-Type: application/json

{
  "username": "user@example.com",
  "password": "password"
}
```

Возвращает JWT токен, который добавляется в cookies как `access_token`.

### Использование токена
- **Cookies:** Автоматически отправляется с каждым запросом
- **Header:** `Authorization: Bearer <token>`

### Роли доступа
- **CHIEF** - доступ к управлению сотрудниками, подразделениями, филиалами, офисами
- **Другие роли** - доступ к управлению ПК и компонентами

## 📊 Основные API маршруты

### Авторизация
- `GET /login` - страница входа
- `POST /api/login` - вход в систему
- `POST /api/logout` - выход из системы
- `GET /api/me` - информация о текущем пользователе

### Сотрудники
- `GET /employee` - список сотрудников (веб)
- `GET /api/employees` - список сотрудников (API)
- `POST /api/employees` - создание сотрудника
- `GET /api/employees/<id>` - информация о сотруднике
- `PUT /api/employees/<id>` - обновление сотрудника
- `DELETE /api/employees/<id>` - удаление сотрудника

### ПК
- `GET /pc` - список ПК (веб)
- `GET /api/pc` - список ПК (API)
- `POST /api/pc` - создание ПК
- `PUT /api/pc/<id>` - обновление ПК
- `DELETE /api/pc/<id>` - удаление ПК

### Компоненты
- `GET /api/cpu` - процессоры
- `GET /api/gpu` - видеокарты
- `GET /api/ram` - оперативная память
- `GET /api/motherboard` - материнские платы
- `GET /api/fan` - вентиляторы
- `GET /api/cooler` - кулеры
- `GET /api/power-unit` - блоки питания
- `GET /api/rom` - накопители

### Организация
- `GET /api/employees` - сотрудники
- `GET /api/branches` - филиалы
- `GET /api/departments` - подразделения
- `GET /api/offices` - офисы

## 🗄️ База данных

Приложение использует PostgreSQL с миграциями через Flask-Migrate.

### Основные таблицы
- `users` - пользователи системы
- `employees` - сотрудники
- `branches` - филиалы компании
- `departments` - подразделения
- `offices` - офисы
- `pc` - компьютеры
- `cpu`, `gpu`, `ram`, `motherboard`, `fan`, `cooler`, `power_unit`, `rom` - компоненты

## 🛠️ Разработка

### Добавление нового маршрута
1. Создайте новый файл в `app/routes/`
2. Создайте blueprint
3. Зарегистрируйте его в `app/__init__.py`

### Добавление новой модели
1. Определите модель в `app/models.py`
2. Создайте миграцию через Flask-Migrate
3. Примените миграцию

### Выполнение миграций
```bash
# Создание новой миграции
flask db migrate -m "Описание изменений"

# Применение миграции
flask db upgrade

# Откат на предыдущую версию
flask db downgrade
```

## 📝 Лицензия

[Укажите вашу лицензию]

## 📧 Контакты

[Ваша информация для контактов]

## 🐛 Решение проблем

### Ошибка подключения к БД
- Проверьте данные подключения в `config.py`
- Убедитесь, что PostgreSQL запущен
- Проверьте наличие файла `.env` с правильными переменными

### Ошибка JWT токена
- Убедитесь, что `SECRET_KEY` установлен в переменных окружения
- Проверьте срок действия токена (`JWT_EXP_DELTA_SECONDS`)

### Ошибка при запуске приложения
- Активируйте виртуальное окружение
- Убедитесь, что установлены все зависимости (`pip install -r requirements.txt`)
- Проверьте версию Python (требуется 3.8+)

---

**Разработано с использованием Flask, SQLAlchemy и PostgreSQL**
