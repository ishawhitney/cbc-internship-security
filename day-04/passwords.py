# Day 4: Passwords and hashing

import hashlib
import os
import hmac

def hash_password(pw):
    salt = os.urandom(16)  # Generate a new random salt
    h = hashlib.pbkdf2_hmac(
        "sha256", pw.encode(), salt, 200_000
    )
    return salt.hex() + ":" + h.hex()

def check_password(pw, stored):
    salt_hex, h_hex = stored.split(":")
    h = hashlib.pbkdf2_hmac(
        "sha256", pw.encode(), bytes.fromhex(salt_hex), 200_000
    )
    return hmac.compare_digest(h.hex(), h_hex)

a = hash_password("MyS3cret!")
b = hash_password("MyS3cret!")

print("Stored value length:", len(a), "characters")
print("Same password, different stored value:", a != b)
print("Right password:", check_password("MyS3cret!", a))
print("Wrong password:", check_password("guess123", a))
print(
    "Plain SHA256 of 'password' (never store like this):",
    hashlib.sha256(b"password").hexdigest()[:16] + "..."
)
