import sqlite3
from models.mail import Mail
from models.bad_event import BadEvent

DB_PATH = "data/mails.db"

class MailService:
    def __init__(self, db_path: str = DB_PATH):
        self.db_path = db_path
        self._init_db()

    def _connect(self):
        return sqlite3.connect(self.db_path)

    def _init_db(self):
        conn = self._connect()
        cur = conn.cursor()

        cur.execute("""
            CREATE TABLE IF NOT EXISTS mails (
                id INTEGER PRIMARY KEY,
                subject TEXT NOT NULL,
                sender TEXT NOT NULL,
                body TEXT NOT NULL,
                right_answer INTEGER NOT NULL,
                bad_event_type TEXT NOT NULL,
                bad_event_text TEXT NOT NULL
            )
        """)

        conn.commit()
        conn.close()

    def load_mails(self):
        conn = self._connect()
        cur = conn.cursor()

        cur.execute("SELECT id, subject, sender, body, right_answer, bad_event_type, bad_event_text FROM mails")
        rows = cur.fetchall()
        conn.close()

        mails = {}
        for row in rows:
            mail_id, subject, sender, body, right_answer, event_type, event_text = row

            bad_event = BadEvent(event_type, event_text)
            mail = Mail(
                id=mail_id,
                subject=subject,
                sender=sender,
                body=body,
                right_answer=bool(right_answer),
                bad_event=bad_event
            )

            mails[mail_id] = mail

        return mails

    def add_mail(self, mail: Mail):
        conn = self._connect()
        cur = conn.cursor()

        cur.execute("""
            INSERT INTO mails (id, subject, sender, body, right_answer, bad_event_type, bad_event_text)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            mail.id,
            mail.subject,
            mail.sender,
            mail.body,
            int(mail.right_answer),
            mail.bad_event.event_type,
            mail.bad_event.text
        ))

        conn.commit()
        conn.close()
