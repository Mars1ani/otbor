from flask import Blueprint, render_template, session, redirect, url_for

main = Blueprint("main", __name__)

@main.route("/club")
def home():
    if "user_name" not in session:
        return redirect(url_for("auth.login"))
    return render_template("main/home.html", name=session["user_name"])

@main.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("auth.login"))
