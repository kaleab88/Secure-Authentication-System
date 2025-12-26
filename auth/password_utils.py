import bcrypt

def hash_password(password: str) -> bytes:
    """
    Hash a plain-text password using bcrypt.
    The password is encoded to bytes before hashing.
    """
    # Generates a new random salt for each hash
    salt = bcrypt.gensalt()
    # Hashes the password using the generated salt
    hashed = bcrypt.hashpw(password.encode(), salt)
    return hashed

def verify_password(password: str, hashed_password: bytes) -> bool:
    """
    Verify a password against its hashed value.
    """
    # bcrypt.checkpw handles hashing the input password with the stored salt
    return bcrypt.checkpw(password.encode(), hashed_password)