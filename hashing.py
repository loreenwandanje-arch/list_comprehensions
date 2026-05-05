import bcrypt

password = "password123".encode()   # convert to bytes

# --- STORING the password ---
salt   = bcrypt.gensalt()           # generates a random salt
hashed = bcrypt.hashpw(password, salt)

print(hashed)
# → b'$2b$12$KIXoMn8A...'          # salt is embedded in the hash!

# --- VERIFYING the password (at login) ---
entered = "password123".encode()

if bcrypt.checkpw(entered, hashed):
    print("Login successful!")
else:
    print("Wrong password!")

    # REGISTRATION:password → add salt → hash → store hash in database

# LOGIN:entered password → add same salt → hash → compare with stored hash