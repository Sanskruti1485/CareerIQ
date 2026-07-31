import sqlite3
import bcrypt

DB_NAME = "users.db"


# -----------------------------
# Create Connection
# -----------------------------
def connect_db():
    return sqlite3.connect(DB_NAME)


# -----------------------------
# Register User
# -----------------------------
def register_user(name, email, password):

    conn = connect_db()
    cursor = conn.cursor()

    # Hash Password
    hashed_password = bcrypt.hashpw(
        password.encode(),
        bcrypt.gensalt()
    )

    try:
        cursor.execute(
            "INSERT INTO users(name,email,password) VALUES(?,?,?)",
            (name, email, hashed_password)
        )

        conn.commit()
        conn.close()

        return True

    except sqlite3.IntegrityError:

        conn.close()
        return False


# -----------------------------
# Login User
# -----------------------------
def login_user(email, password):

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM users WHERE email=?",
        (email,)
    )

    user = cursor.fetchone()

    conn.close()

    if user:

        stored_password = user[3]

        if bcrypt.checkpw(
            password.encode(),
            stored_password
        ):
            return user

    return None