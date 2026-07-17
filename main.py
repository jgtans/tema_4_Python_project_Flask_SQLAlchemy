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


# Создана модель Notes, добавлена колонка subtitle
class Notes(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    subtitle = db.Column(db.String(100))
    text = db.Column(db.Text, nullable=False)


@app.route("/")
def index():
    return render_template("index.html")

# Выгрузка данных на страницу "Дневник программиста"
@app.route("/notes")
def notes():
    all_notes = Notes.query.all()
    return render_template("notes.html", notes=all_notes)


# Обработка данных формы и сохранение в БД
@app.route("/add_note", methods=["POST"])
def add_note():
    title = request.form.get("title")
    text = request.form.get("text")

    if title and text:
        note = Notes(title=title, text=text)
        db.session.add(note)
        db.session.commit()

    return redirect(url_for("notes"))


if __name__ == "__main__":
    app.run(debug=True)