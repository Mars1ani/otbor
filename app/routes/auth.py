import re
from flask import Blueprint, render_template, request, redirect, url_for, session
from werkzeug.security import generate_password_hash, check_password_hash
from app.database import get_db

auth = Blueprint("auth", __name__)

def valid_email(email):
    return re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email) is not None

@auth.route("/", methods=["GET"])
def index():
    return redirect(url_for("auth.login"))

@auth.route("/login", methods=["GET", "POST"])
def login():
    error = ""
    email = ""
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        user = get_db().execute(
            "SELECT * FROM users WHERE email = ?", (email,)
        ).fetchone()
        if user and check_password_hash(user["password"], password):
            session["user_name"] = user["name"]
            return redirect(url_for("main.home"))
        error = "Не удалось войти. Проверьте email и пароль."
    return render_template("auth/login.html", error=error, email=email)

@auth.route("/signup", methods=["GET", "POST"])
def signup():
    error = ""
    name = ""
    email = ""
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        confirm = request.form.get("confirm_password", "")
        terms = request.form.get("terms")

        if not all([name, email, password, confirm]):
            error = "Заполните все поля."
        elif not valid_email(email):
            error = "Введите корректный email."
        elif len(password) < 6:
            error = "Пароль должен содержать не менее 6 символов."
        elif password != confirm:
            error = "Пароли не совпадают."
        elif not terms:
            error = "Необходимо принять условия клуба."
        else:
            try:
                db = get_db()
                db.execute(
                    "INSERT INTO users (name, email, password) VALUES (?, ?, ?)",
                    (name, email, generate_password_hash(password))
                )
                db.commit()
                session["user_name"] = name
                return redirect(url_for("main.home"))
            except Exception:
                error = "Этот email уже зарегистрирован."
    return render_template("auth/signup.html", error=error, name=name, email=email)
