from account import Account
from crypt import encryptEntry, decryptEntry,deriveKey,verifyMasterPassword
import sqlite3
from datetime import datetime, timezone

MASTERDBPATH = "./db/master.db"


def GetSalt():
    conn = sqlite3.Connection(MASTERDBPATH)
    cur = conn.cursor()
    cur.execute("SELECT salt FROM vault_meta WHERE id = 1")
    conn.close()
    return cur.fetchone()

#Method that attempts password login and returns key into memory
def loginAttempt():
    password = input("Please input master password: ")

    conn = sqlite3.Connection(MASTERDBPATH)
    cur = conn.cursor()
    storedHash, keySalt = cur.execute("SELECT password_hash, salt FROM vault_meta WHERE id = 1").fetchone()

    if not verifyMasterPassword(password, storedHash):
        raise SystemExit("Wrong master password")

    return deriveKey(password, keySalt)

def addEntry(key, entry):
    nonce, ciphertext = encryptEntry(key,entry)
    now = datetime.now(timezone.utc).isoformat()
    conn = sqlite3.Connection(MASTERDBPATH)
    cur = conn.cursor()
    cur.execute("""
            INSERT INTO entries (nonce, ciphertext, updated_at) VALUES (?, ?, ?)""",
            (nonce,ciphertext,now),)
    