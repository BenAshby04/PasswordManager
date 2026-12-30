from cryptography.fernet import Fernet
from cryptography.hazmat.primitives.kdf.argon2 import Argon2id
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.exceptions import InvalidKey
from argon2.low_level import Type, hash_secret_raw
import os
import json

MASTERDBPATH = "./db/master.db"
KEYPATH = "./db/dbKey.key"

def hashMasterPassword(password: str, salt: bytes):
    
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

def deriveKey(masterPassword, keySalt):
    return hash_secret_raw(
        secret=masterPassword.encode("utf-8"),
        salt=keySalt,
        time_cost=3,
        memory_cost= 64*1024,
        parallelism=4,
        hash_len=32,
        type=Type.ID
    )

def encryptEntry(key, entry):
    nonce = os.urandom(12)
    plainText = json.dumps(entry).encode("utf-8")
    return nonce, AESGCM(nonce,plainText,None)

def decryptEntry(key,nonce,cipherText):
    plaintext = AESGCM(key).decrypt(nonce,cipherText,None)
    return json.loads(plaintext)

# def encrypt():
#     fernet = Fernet(getKey())
#     with open (MASTERDBPATH, "rb") as f:
#         original = f.read()

#     encrypted = fernet.encrypt(original)

#     with open(MASTERDBPATH, "wb"):
#         f.write(encrypted)

# def decrypt():
#     fernet = Fernet(getKey())
#     with open(MASTERDBPATH, "rb") as f:
#         encrypted = f.read()

#     original = fernet.decrypt(encrypted)

#     with open(MASTERDBPATH, "wb") as f:
#         f.write(original)