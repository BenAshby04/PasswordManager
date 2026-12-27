from cryptography.fernet import Fernet

MASTERDBPATH = "./db/master.db"
KEYPATH = "./db/dbKey.key"

def getKey():
    with open (KEYPATH, "r") as f:
        key = f.readline()
    return key


def encrypt():
    fernet = Fernet(getKey())
    with open (MASTERDBPATH, "rb") as f:
        original = f.read()

    encrypted = fernet.encrypt(original)

    with open(MASTERDBPATH, "wb"):
        f.write(encrypted)

def decrypt():
    fernet = Fernet(getKey())
    with open(MASTERDBPATH, "rb") as f:
        encrypted = f.read()

    original = fernet.decrypt(encrypted)

    with open(MASTERDBPATH, "wb") as f:
        f.write(original)