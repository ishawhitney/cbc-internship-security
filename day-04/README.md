# Day 4: Passwords and hashing

**What I built:** Implemented password hashing and verification using PBKDF2-HMAC-SHA256, a random salt, and constant-time comparison.

**What it printed:** The stored value was 97 characters. The same password produced different stored values. The correct password returned `True`, while the wrong password returned `False`.

**What I learned:** Random salts make stored hashes unique, PBKDF2 makes password guessing more computationally expensive, and constant-time comparison helps reduce timing-based information leaks.

## Why does the same password produce two different stored values?

Each call to `hash_password()` generates a new 16-byte random salt using `os.urandom(16)`. PBKDF2 uses this salt along with the password to derive the hash. Therefore, even identical passwords produce different stored values. The salt is stored alongside the hash for later verification.

## Output

![output](output.png)
