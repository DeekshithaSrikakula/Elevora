"""
ELEVORA - Authentication Module
Secure password hashing using Python's standard hashlib (PBKDF2-HMAC-SHA256).
No external binary dependencies needed.
"""

import hashlib
import os
import secrets
from core.database import (
    get_user_by_username_or_email,
    create_user,
    get_profile,
    update_user_password
)

def generate_salt():
    """Generates a secure random 16-byte hex salt."""
    return secrets.token_hex(16)

def hash_password(password: str, salt: str) -> str:
    """Hashes a password with a salt using PBKDF2-HMAC-SHA256 with 100,000 iterations."""
    pwd_bytes = password.encode('utf-8')
    salt_bytes = salt.encode('utf-8')
    key = hashlib.pbkdf2_hmac('sha256', pwd_bytes, salt_bytes, 100000)
    return key.hex()

def register_user(username: str, email: str, password: str):
    """
    Validates and registers a new user.
    Returns: (success: bool, message: str, user_data: dict)
    """
    username = username.strip()
    email = email.strip().lower()

    if not username or len(username) < 3:
        return False, "Username must be at least 3 characters.", None

    if not email or "@" not in email or "." not in email:
        return False, "Please enter a valid email address.", None

    if not password or len(password) < 6:
        return False, "Password must be at least 6 characters.", None

    # Check if user already exists
    existing = get_user_by_username_or_email(username)
    if existing:
        return False, f"Username '{username}' is already taken.", None

    existing_email = get_user_by_username_or_email(email)
    if existing_email:
        return False, f"An account with email '{email}' already exists.", None

    salt = generate_salt()
    pwd_hash = hash_password(password, salt)

    user_id = create_user(username, email, pwd_hash, salt)
    
    user_data = {
        "id": user_id,
        "username": username,
        "email": email
    }
    return True, "Account created successfully! Welcome to ELEVORA.", user_data

def authenticate_user(identifier: str, password: str):
    """
    Authenticates a user via username or email.
    Returns: (success: bool, message: str, user_dict: dict)
    """
    identifier = identifier.strip()
    if not identifier or not password:
        return False, "Please enter both username/email and password.", None

    user = get_user_by_username_or_email(identifier)
    if not user:
        return False, "No account found with that username or email.", None

    # Verify password hash (check both exact and trimmed to prevent accidental whitespace failures)
    computed_hash = hash_password(password, user["salt"])
    computed_hash_trimmed = hash_password(password.strip(), user["salt"])
    if secrets.compare_digest(computed_hash, user["password_hash"]) or secrets.compare_digest(computed_hash_trimmed, user["password_hash"]):
        user_info = {
            "id": user["id"],
            "username": user["username"],
            "email": user["email"]
        }
        return True, "Login successful!", user_info
    else:
        return False, "Incorrect password. Click 'Forgot password?' above to reset it.", None

def reset_user_password(identifier: str, new_password: str):
    """
    Resets the password for a user identified by username or email.
    Returns: (success: bool, message: str)
    """
    identifier = identifier.strip()
    new_password = new_password.strip()

    if not identifier:
        return False, "Please enter your username or registered email."

    if not new_password or len(new_password) < 6:
        return False, "New password must be at least 6 characters."

    user = get_user_by_username_or_email(identifier)
    if not user:
        return False, "No account found with that username or email."

    salt = generate_salt()
    pwd_hash = hash_password(new_password, salt)

    success = update_user_password(identifier, pwd_hash, salt)
    if success:
        return True, "Password has been reset successfully! You can now log in."
    else:
        return False, "Failed to update password. Please try again."
