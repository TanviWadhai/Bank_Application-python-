from datetime import datetime
from database import get_connection

class TransactionService:

    def add(self, acc_no, txn_type, amount):
        conn = get_connection()
        cur = conn.cursor()

        cur.execute(
            "INSERT INTO transactions (acc_no, type, amount, time) VALUES (?, ?, ?, ?)",
            (acc_no, txn_type, amount, str(datetime.now()))
        )

        conn.commit()
        conn.close()

    def history(self, acc_no):
        conn = get_connection()
        cur = conn.cursor()

        cur.execute(
            "SELECT type, amount, time FROM transactions WHERE acc_no=?",
            (acc_no,)
        )

        rows = cur.fetchall()
        conn.close()
        return rows
