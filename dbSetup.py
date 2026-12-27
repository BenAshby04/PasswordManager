import sqlite3
import os

MASTERDBPATH = "./db/master.db"

def checkIfExists():
    if not os.path.isfile(MASTERDBPATH):
        createDB()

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
    
    conn.commit()
    conn.close()
    