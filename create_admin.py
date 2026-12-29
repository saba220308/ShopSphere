
import getpass
from werkzeug.security import generate_password_hash
from database import get_db_connection


def create_admin():
    print("=== ShopSphere Admin Setup ===")

    name = input("Admin name: ").strip()
    email = input("Admin email: ").strip().lower()
    password = getpass.getpass("Create admin password: ")
    confirm = getpass.getpass("Confirm password: ")

    if not name or not email:
        print("Name and email are required.")
        return

    if len(password) < 8:
        print("Password must contain at least 8 characters.")
        return

    if password != confirm:
        print("Passwords do not match.")
        return

    conn = get_db_connection()

    try:
        conn.execute("""
            INSERT INTO users (name, email, password, role)
            VALUES (?, ?, ?, 'admin')
        """, (name, email, generate_password_hash(password)))

        conn.commit()
        print("Admin account created successfully.")

    except Exception as error:
        print("Could not create admin account:", error)

    finally:
        conn.close()


if __name__ == "__main__":
    create_admin()
