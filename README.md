# 🐍 Личный блог на Flask — авторизация пользователей

Учебный проект на фреймворке **Flask** с использованием **SQLAlchemy** и **Flask-Migrate**.
Реализована система регистрации и входа пользователей, генерация токена сессии
и проверка срока его действия с автоматическим перенаправлением на страницу входа.

---

## 🧰 Стек технологий

- **Python 3.14**
- **Flask** — веб-фреймворк
- **Flask-SQLAlchemy** — ORM для работы с БД
- **Flask-Migrate** — миграции схемы БД (Alembic)
- **SQLite** — база данных (`instance/flask.db`)
- **Jinja2** — шаблонизатор
- **secrets** — криптографически стойкая генерация токенов

---

## ✨ Функционал (соответствие заданию)

| №  | Требование                                                | Статус |
|----|-----------------------------------------------------------|:------:|
| 01 | Страница `/home` с двумя кнопками — *Регистрация* и *Логин* | ✅ |
| 02 | Страница `/register` с формой (логин, email, пароль)        | ✅ |
| 03 | Страница `/login` с формой (логин, пароль)                  | ✅ |
| 04 | Модель `User` с колонками `id`, `username`, `email`, `password` | ✅ |
| 05 | Миграция базы данных                                        | ✅ |
| 06 | Работа `/register` — добавление пользователя в БД           | ✅ |
| 07 | Работа `/login` — проверка данных и редирект на основную страницу | ✅ |
| 08 | Генерация токена для каждого пользователя                   | ✅ |
| 09 | Проверка срока действия токена + редирект на `/login`       | ✅ |

---

## 🗂 Структура проекта

```text
tema_4_Python_project_Flask_SQLAlchemy/
│
├── main.py                 # точка входа, маршруты, модель User, декоратор токена
├── requirements.txt        # зависимости
├── .gitignore              # игнор .venv, instance/, __pycache__ и т.п.
├── README.md
│
├── instance/
│   └── flask.db            # SQLite-база (создаётся автоматически)
│
├── migrations/             # миграции Alembic (Flask-Migrate)
│   └── versions/
│
├── static/
│   ├── css/
│   │   └── index.css
│   └── img/
│
└── templates/
    ├── base.html           # базовый шаблон (навигация + flash-сообщения)
    ├── home.html           # стартовая страница с 2 кнопками
    ├── register.html       # форма регистрации
    ├── login.html          # форма входа
    └── main.html           # защищённая основная страница
```

---

## 🗄 Модель базы данных

```python
class User(db.Model):
    id       = db.Column(db.Integer,     primary_key=True)
    username = db.Column(db.String(80),  unique=True, nullable=False)
    email    = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(120), nullable=False)
```

---

## 🔐 Как работает авторизация и токен

1. При успешном входе на `/login` сервер генерирует токен:
   ```python
   session['token'] = secrets.token_hex(16)
   session['token_expiration'] = time.time() + 3600   # время жизни — 1 час
   ```
2. Защищённые маршруты обёрнуты декоратором `@token_required`,
   который при каждом запросе сверяет текущее время с `token_expiration`.
3. Если токен отсутствует или просрочен — сессия очищается,
   выводится flash-сообщение и происходит редирект на `/login`.

---

##  Маршруты

| Метод       | URL          | Защита | Описание                                  |
|-------------|--------------|:------:|-------------------------------------------|
| `GET`       | `/home`      |   —    | Стартовая страница с кнопками             |
| `GET, POST` | `/register`  |   —    | Регистрация нового пользователя           |
| `GET, POST` | `/login`     |   —    | Вход и выдача токена                      |
| `GET`       | `/` , `/main`|  ✅    | Основная страница (требует валидный токен)|
| `GET`       | `/logout`    |   —    | Выход и очистка сессии                    |

---

## 🚀 Установка и запуск

### 1. Клонируйте репозиторий
```bash
git clone https://github.com/jgtans/tema_4_Python_project_Flask_SQLAlchemy.git
cd tema_4_Python_project_Flask_SQLAlchemy
```

### 2. Создайте виртуальное окружение и активируйте его
```bash
# Windows
python -m venv .venv
.venv\Scripts\activate

# Linux / macOS
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Установите зависимости
```bash
pip install -r requirements.txt
```

### 4. Укажите переменную окружения `FLASK_APP`

> ⚠️ Команда зависит от оболочки:

| Оболочка              | Команда                          |
|-----------------------|----------------------------------|
| Linux / macOS (bash)  | `export FLASK_APP=main.py`       |
| Windows **CMD**       | `set FLASK_APP=main.py`          |
| Windows **PowerShell**| `$env:FLASK_APP = "main.py"`     |


### 5. Примените миграции базы данных
```bash
flask db upgrade
```
> Если папки `migrations/` ещё нет (чистый клон без миграций), выполните один раз:
> ```bash
> flask db init
> flask db migrate -m "init User model"
> flask db upgrade
> ```

### 6. Запустите сервер
```bash
flask run
# или
python main.py
```
Откройте в браузере: <http://127.0.0.1:5000/home>

---

## 🧪 Сценарий проверки

1. Перейти на `/home` → увидеть две кнопки.
2. Нажать **Регистрация** → заполнить форму → пользователь появляется в таблице `user`.
3. Нажать **Логин** → ввести данные → редирект на основную страницу, токен создан.
4. Открыть `/logout` → сессия очищена.
5. Попытка зайти на `/` без входа (или после истечения токена) → редирект на `/login`.

---

## 📝 Зависимости (`requirements.txt`)

```text
Flask
Flask-SQLAlchemy
Flask-Migrate
```
