import sqlite3
import bcrypt
import getpass

DB_NAME = "users.db"
MAX_ATTEMPTS = 3

def init_db():
    """Create users table if it doesn't exist"""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            failed_attempts INTEGER DEFAULT 0,
            is_locked INTEGER DEFAULT 0
        )
    """)
    conn.commit()
    conn.close()

def register_user():
    """Register a new user with hashed password"""
    username = input("Choose a username: ").strip()

    if not username:
        print("Username cannot be empty.")
        return

    password = getpass.getpass("Choose a password: ")

    if len(password) < 8:
        print("Password must be at least 8 characters.")
        return

    password_hash = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    try:
      
        cursor.execute(
            "INSERT INTO users (username, password_hash) VALUES (?, ?)",
            (username, password_hash.decode('utf-8'))
        )
        conn.commit()
        print(f"User '{username}' registered successfully!")
    except sqlite3.IntegrityError:
        print("Username already exists. Try another one.")
    finally:
        conn.close()

def login_user():
    """Login with account lockout protection"""
    username = input("Username: ").strip()
    password = getpass.getpass("Password: ")

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute(
        "SELECT password_hash, failed_attempts, is_locked FROM users WHERE username = ?",
        (username,)
    )
    result = cursor.fetchone()

    if not result:
        print("Invalid username or password.")
        conn.close()
        return

    stored_hash, failed_attempts, is_locked = result

    if is_locked:
        print("Account is locked due to too many failed attempts. Contact admin.")
        conn.close()
        return

    if bcrypt.checkpw(password.encode('utf-8'), stored_hash.encode('utf-8')):
        print(f"Welcome back, {username}! Login successful.")
        # Reset failed attempts on success
        cursor.execute(
            "UPDATE users SET failed_attempts = 0 WHERE username = ?",
            (username,)
        )
        conn.commit()
    else:
        failed_attempts += 1
        print(f"Invalid username or password. Attempt {failed_attempts}/{MAX_ATTEMPTS}")

        if failed_attempts >= MAX_ATTEMPTS:
            cursor.execute(
                "UPDATE users SET failed_attempts = ?, is_locked = 1 WHERE username = ?",
                (failed_attempts, username)
            )
            print("Account locked after 3 failed attempts to prevent brute-force attack.")
        else:
            cursor.execute(
                "UPDATE users SET failed_attempts = ? WHERE username = ?",
                (failed_attempts, username)
            )
        conn.commit()

    conn.close()

def main():
    init_db()
    print("=== Secure Login System - Faith Mbuya ===")
    while True:
        print("\n1. Register")
        print("2. Login")
        print("3. Exit")
        choice = input("Choose an option (1/2/3): ").strip()

        if choice == "1":
            register_user()
        elif choice == "2":
            login_user()
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Try again.")

if __name__ == "__main__":
    main()
