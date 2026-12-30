import sqlite3
import os
from cryptography.fernet import Fernet
from crypt import hashMasterPassword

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
    password_hash   TEXT NOT NULL,
    salt            BLOB NOT NULL)""")
    conn.commit()

    row = cur.execute("SELECT * FROM vault_meta LIMIT 1").fetchone()
    if row is not None:
        pass
    masterPassword = input("Please enter your master password: ")
    salt = os.urandom(16)
    hashedMaster = hashMasterPassword(masterPassword,salt)
    
    cur.execute("INSERT OR IGNORE INTO vault_meta VALUES (1,?)", (hashedMaster, salt))
        
    conn.commit()
    conn.close()

def createEncryptionKey():
    key = Fernet.generate_key()

    with open(KEYPATH, 'wb') as f:
        f.write(key)