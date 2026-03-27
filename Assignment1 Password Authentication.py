import hashlib

# Function to hash password
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

# Store a hashed password (simulate signup)
stored_password_hash = hash_password("MyStrong@123")

# Authentication function
def authenticate():
    entered_password = input("Enter your password: ")
    entered_password_hash = hash_password(entered_password)

    if entered_password_hash == stored_password_hash:
        print("Access Granted ")
    else:
        print("Access Denied ")

# Run authentication
authenticate()