import random
from database import get_connection
from exceptions import AccountError

class AccountService:

    def create_account(self, username):
        conn = get_connection()
        cur = conn.cursor()

        acc_no = random.randint(100000, 999999)

        cur.execute(
            "INSERT INTO accounts VALUES (?, ?, ?)",
            (acc_no, username, 0.0)
        )

        conn.commit()
        conn.close()
        return acc_no

    def deposit(self, acc_no, amount):
        conn = get_connection()
        cur = conn.cursor()

        cur.execute(
            "UPDATE accounts SET balance = balance + ? WHERE acc_no=?",
            (amount, acc_no)
        )

        if cur.rowcount == 0:
            raise AccountError("Account not found")

        conn.commit()
        conn.close()

    def withdraw(self, acc_no, amount):
        conn = get_connection()
        cur = conn.cursor()

        cur.execute(
            "SELECT balance FROM accounts WHERE acc_no=?",
            (acc_no,)
        )

        row = cur.fetchone()
        if not row:
            raise AccountError("Account not found")

        if row[0] < amount:
            raise AccountError("Insufficient balance")

        cur.execute(
            "UPDATE accounts SET balance = balance - ? WHERE acc_no=?",
            (amount, acc_no)
        )

        conn.commit()
        conn.close()

    def balance(self, acc_no):
        conn = get_connection()
        cur = conn.cursor()

        cur.execute(
            "SELECT balance FROM accounts WHERE acc_no=?",
            (acc_no,)
        )

        row = cur.fetchone()
        conn.close()
        return row[0]
