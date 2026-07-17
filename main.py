from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///flask.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)
migrate = Migrate(app, db)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(64), unique=True, nullable=False)
    email = db.Column(db.String(128), unique=True, nullable=False)

class Notes(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    subtitle = db.Column(db.String(100))
    text = db.Column(db.Text, nullable=False)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/notes")
def notes():
    all_notes = Notes.query.all()
    return render_template("notes.html", notes=all_notes)

@app.route("/add_note", methods=["POST"])
def add_note():
    title = request.form.get("title")
    subtitle = request.form.get("subtitle")
    text = request.form.get("text")

    if title and text:
        note = Notes(title=title, subtitle=subtitle, text=text)
        db.session.add(note)
        db.session.commit()

    return redirect(url_for("notes"))

# Инициализация БД и добавление записи о 4-й теме
with app.app_context():
    db.create_all()  # Гарантирует создание таблиц
    if not Notes.query.filter_by(text="Многие ко многим").first():
        new_note = Notes(
            title="Тема 4",
            subtitle="Отношения в БД",
            text="Многие ко многим"
        )
        db.session.add(new_note)
        db.session.commit()

if __name__ == "__main__":
    app.run(debug=True)