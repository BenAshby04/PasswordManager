import sqlite3
import os

MASTERDBPATH = "./db/master.db"

def checkIfExists():
    if not os.path.isfile(MASTERDBPATH):
        createDB()

def createDB():
    pass