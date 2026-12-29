
import os
import sqlite3

from dotenv import load_dotenv
from flask import (
    Flask, render_template, request, redirect,
    url_for, session, flash, abort
)
from flask_wtf.csrf import CSRFProtect
from werkzeug.security import generate_password_hash, check_password_hash

from database import get_db_connection

load_dotenv()

app = Flask(__name__)

secret_key = os.getenv("SHOPSPHERE_SECRET_KEY")
if not secret_key:
    raise RuntimeError(
        "SHOPSPHERE_SECRET_KEY is missing. Add it to your .env file."
    )

app.config["SECRET_KEY"] = secret_key
app.config["SESSION_COOKIE_HTTPONLY"] = True
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"
app.config["SESSION_COOKIE_SECURE"] = False  # Set True when deployed with HTTPS

csrf = CSRFProtect(app)


@app.context_processor
def inject_user():
    return {"current_user": session.get("user")}


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/products")
def products():
    conn = get_db_connection()
    products = conn.execute("""
        SELECT
            p.product_id AS id,
            p.product_name AS name,
            c.category_name AS category,
            p.price,
            p.description,
            p.icon,
            p.stock,
            p.rating
        FROM products p
        JOIN categories c ON p.category_id = c.category_id
        ORDER BY p.product_id
    """).fetchall()
    conn.close()

    return render_template(
        "products.html",
        products=products,
        selected_category="All"
    )


@app.route("/product/<int:product_id>")
def product_detail(product_id):
    conn = get_db_connection()
    product = conn.execute("""
        SELECT
            p.product_id AS id,
            p.product_name AS name,
            c.category_name AS category,
            p.price,
            p.description,
            p.icon,
            p.stock,
            p.rating
        FROM products p
        JOIN categories c ON p.category_id = c.category_id
        WHERE p.product_id = ?
    """, (product_id,)).fetchone()
    conn.close()

    if product is None:
        abort(404)

    return render_template("product_detail.html", product=product)


@app.route("/register", methods=["GET", "POST"])
def register():
    if session.get("user"):
        return redirect(url_for("dashboard"))

    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        confirm_password = request.form.get("confirm_password", "")

        if not name or not email or not password:
            flash("Please complete all required fields.", "error")
            return render_template("register.html")

        if len(password) < 8:
            flash("Password must contain at least 8 characters.", "error")
            return render_template("register.html")

        if password != confirm_password:
            flash("Passwords do not match.", "error")
            return render_template("register.html")

        password_hash = generate_password_hash(password)

        conn = get_db_connection()
        try:
            conn.execute("""
                INSERT INTO users (name, email, password, role)
                VALUES (?, ?, ?, 'user')
            """, (name, email, password_hash))
            conn.commit()
        except sqlite3.IntegrityError:
            flash("An account with this email already exists.", "error")
            return render_template("register.html")
        finally:
            conn.close()

        flash("Registration successful. Please log in.", "success")
        return redirect(url_for("login"))

    return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if session.get("user"):
        return redirect(url_for("dashboard"))

    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        conn = get_db_connection()
        user = conn.execute("""
            SELECT user_id, name, email, password, role
            FROM users
            WHERE email = ?
        """, (email,)).fetchone()
        conn.close()

        if user and check_password_hash(user["password"], password):
            session.clear()
            session["user"] = {
                "id": user["user_id"],
                "name": user["name"],
                "email": user["email"],
                "role": user["role"]
            }
            flash("Welcome back!", "success")
            return redirect(url_for("dashboard"))

        flash("Invalid email or password.", "error")

    return render_template("login.html")


@app.route("/logout", methods=["POST"])
def logout():
    session.clear()
    flash("You have been logged out.", "success")
    return redirect(url_for("home"))


@app.route("/dashboard")
def dashboard():
    user = session.get("user")
    if not user:
        flash("Please log in to continue.", "error")
        return redirect(url_for("login"))

    if user["role"] == "admin":
        return redirect(url_for("admin_dashboard"))

    conn = get_db_connection()
    order_count = conn.execute("""
        SELECT COUNT(*) FROM orders WHERE user_id = ?
    """, (user["id"],)).fetchone()[0]
    conn.close()

    return render_template(
        "user_dashboard.html",
        user=user,
        order_count=order_count
    )


@app.route("/admin")
def admin_dashboard():
    user = session.get("user")

    if not user:
        flash("Please log in first.", "error")
        return redirect(url_for("login"))

    if user["role"] != "admin":
        abort(403)

    conn = get_db_connection()
    total_users = conn.execute(
        "SELECT COUNT(*) FROM users WHERE role = 'user'"
    ).fetchone()[0]
    total_products = conn.execute(
        "SELECT COUNT(*) FROM products"
    ).fetchone()[0]
    total_orders = conn.execute(
        "SELECT COUNT(*) FROM orders"
    ).fetchone()[0]
    conn.close()

    return render_template(
        "admin_dashboard.html",
        user=user,
        total_users=total_users,
        total_products=total_products,
        total_orders=total_orders
    )


@app.route("/database-status")
def database_status():
    conn = get_db_connection()
    total_products = conn.execute(
        "SELECT COUNT(*) FROM products"
    ).fetchone()[0]
    conn.close()

    return {
        "database": "SQLite",
        "status": "Connected",
        "total_products": total_products
    }


if __name__ == "__main__":
    app.run(debug=True)
