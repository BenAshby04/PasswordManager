from account import Account
from crypt import encrypt, decrypt
import sqlite3

MASTERDBPATH = "./db/master.db"

def AddPassword(account):
    decrypt()
    conn = sqlite3.Connection(MASTERDBPATH)
    cur = conn.cursor()
    cur.execute("""INSERT INTO credentials (website_name, url, username, password, notes)
            VALUES (?, ?, ?, ?, ?);""",
            (account.website, account.url, account.username, account.password, account.notes))
    conn.commit()
    conn.close()
    encrypt()

def GetSalt():
    conn = sqlite3.Connection(MASTERDBPATH)
    cur = conn.cursor()
    cur.execute("SELECT salt FROM vault_meta WHERE id = 1")
    conn.close()
    return cur.fetchone()