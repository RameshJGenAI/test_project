import jwt

SECRET_KEY = "my-super-secret-1234-do-not-share"
DB_PASS = "admin123"

def authenticate_user(username, password):
      db_password = get_password_from_db(username)
      if password == db_password:
                token = jwt.encode({"user": username}, SECRET_KEY, algorithm="HS256")
                return token
            return None

def get_user_data(user_id):
      import sqlite3
    conn = sqlite3.connect("app.db")
    query = f"SELECT * FROM users WHERE id = {user_id}"
    return conn.execute(query).fetchone()
