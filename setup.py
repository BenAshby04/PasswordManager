import sqlite3
import os
from cryptography.fernet import Fernet

MASTERDBPATH = "./db/master.db"
KEYPATH = "./db/dbKey.key"

def checkIfExists():
    if not os.path.isfile(MASTERDBPATH):
        createDB()
    if not os.path.isfile(KEYPATH):
        createEncryptionKey()
        
def createDB():
    conn = sqlite3.Connection(MASTERDBPATH)
    cur = conn.cursor()
    cur.execute("""CREATE TABLE IF NOT EXISTS credentials (
    id           INTEGER PRIMARY KEY AUTOINCREMENT,
    website_name TEXT NOT NULL,
    url          TEXT,
    username     TEXT NOT NULL,
    password     TEXT NOT NULL,
    notes        TEXT
                        );""")
    cur.execute("""CREATE TABLE IF NOT EXISTS vault_meta(
    id              INTEGER PRIMARY KEY CHECK (id=1),
    salt            BLOB NOT NULL )""")
    cur.execute("INSERT OR IGNORE INTO vault_meta VALUES (1,?)", (os.urandom(16),))
    
    conn.commit()
    conn.close()

def createEncryptionKey():
    key = Fernet.generate_key()

    with open(KEYPATH, 'wb') as f:
        f.write(key)