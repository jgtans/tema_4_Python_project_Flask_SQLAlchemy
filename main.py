import secrets
import time
from functools import wraps
from flask import Flask, render_template, request, redirect, url_for, session, flash
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

app = Flask(__name__)
app.config['SECRET_KEY'] = 'super_secret_key_for_session_123'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///blog.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)
migrate = Migrate(app, db)


# --- 04. Модель User с колонками id, username, email, password ---
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(120), nullable=False)


# --- 09. Декоратор для проверки срока действия токена ---
def token_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        token = session.get('token')
        expiration = session.get('token_expiration')

        # Если токена нет или текущее время больше времени истечения
        if not token or not expiration or time.time() > expiration:
            session.clear()  # Очищаем сессию
            flash('Сессия истекла или вы не авторизованы. Войдите в систему.')
            return redirect(url_for('login'))

        return f(*args, **kwargs)

    return decorated


# --- 01. Страница /home с 2 кнопками (K2) ---
@app.route('/home')
def home():
    return render_template('home.html')


# --- 02, 06. Страница /register (K3) ---
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')

        if not username or not email or not password:
            flash('Все поля обязательны для заполнения!')
            return redirect(url_for('register'))

        if User.query.filter((User.username == username) | (User.email == email)).first():
            flash('Пользователь с таким логином или email уже существует!')
            return redirect(url_for('register'))

        new_user = User(username=username, email=email, password=password)
        db.session.add(new_user)
        db.session.commit()

        flash('Регистрация успешна! Теперь вы можете войти.')
        return redirect(url_for('login'))

    return render_template('register.html')


# --- 03, 07, 08. Страница /login (K3, K4) ---
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')

        user = User.query.filter_by(username=username, password=password).first()

        if user:
            # 08. Генерация токена для пользователя
            session['token'] = secrets.token_hex(16)
            # Устанавливаем срок действия токена (например, 60 секунд для теста, или 3600 для 1 часа)
            session['token_expiration'] = time.time() + 3600

            return redirect(url_for('main_page'))
        else:
            flash('Неверный логин или пароль!')
            return redirect(url_for('login'))

    return render_template('login.html')


# --- Основная защищенная страница ---
@app.route('/')
@app.route('/main')
@token_required
def main_page():
    return render_template('main.html', username=session.get('username', 'Пользователь'))


@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('home'))


if __name__ == '__main__':
    app.run(debug=True)