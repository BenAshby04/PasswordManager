from cryptography.fernet import Fernet
from cryptography.hazmat.primitives.kdf.argon2 import Argon2id
from cryptography.exceptions import InvalidKey
import os

MASTERDBPATH = "./db/master.db"
KEYPATH = "./db/dbKey.key"

def hashMasterPassword(password: str):
    salt = os.urandom(16)

    kdf = Argon2id(
        salt=salt,
        length=32,
        iterations= 3,
        lanes = 4,
        memory_cost= 64 * 1024
    )

    return kdf.derive_phc_encoded(password.encode("utf-8"))

def verifyMasterPassword(password: str, storedHash: str):

    try:
        Argon2id.verify_phc_encoded(password.encode("utf-8"), storedHash)
    except InvalidKey:
        return False
    return True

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