from database import get_connection
from exceptions import AuthenticationError

class AuthService:

    def register(self, username, password):
        conn = get_connection()
        cur = conn.cursor()

        cur.execute("SELECT * FROM users WHERE username=?", (username,))
        if cur.fetchone():
            raise AuthenticationError("User already exists")

        cur.execute(
            "INSERT INTO users VALUES (?, ?)",
            (username, password)
        )

        conn.commit()
        conn.close()

    def login(self, username, password):
        conn = get_connection()
        cur = conn.cursor()

        cur.execute(
            "SELECT * FROM users WHERE username=? AND password=?",
            (username, password)
        )

        if not cur.fetchone():
            raise AuthenticationError("Invalid username or password")

        conn.close()
