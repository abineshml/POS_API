
#pip install cryptography
from cryptography.fernet import Fernet

# Generate a secure encryption key
key = Fernet.generate_key()

# Create secret.key and save the key inside it
with open("secret.key", "wb") as key_file:
    key_file.write(key)

print("secret.key created successfully!")
print("Key:", key.decode())
