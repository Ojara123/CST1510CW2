import bcrypt
import sqlite3

class AuthManager:
    def __init__(self, db_path="platform.db"):
        self.db_path = db_path

    def hash_password(self, password: str) -> bytes:
        return bcrypt.hashpw(password.encode(), bcrypt.gensalt())

    def verify_password(self, password: str, hashed: bytes) -> bool:
        return bcrypt.checkpw(password.encode(), hashed)

    def register_user(self, username, password, role):
        conn = sqlite3.connect(self.db_path)
        cur = conn.cursor()
        hashed = self.hash_password(password)

        cur.execute("INSERT INTO users (username, password_hash, role) VALUES (?, ?, ?)",
                    (username, hashed, role))
        conn.commit()
        conn.close()
        print("User registered successfully.")

    def login(self, username, password):
        conn = sqlite3.connect(self.db_path)
        cur = conn.cursor()
        cur.execute("SELECT password_hash, role FROM users WHERE username=?", (username,))
        row = cur.fetchone()
        conn.close()

        if row and self.verify_password(password, row[0]):
            return True, row[1]
        return False, None
