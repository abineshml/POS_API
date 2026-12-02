from sqlalchemy.orm import Session, declarative_base
from sqlalchemy import Column, Integer, String
from models.loginModel import  register
from cryptography.fernet import Fernet,InvalidToken





def load_key():
    with open("secret.key", "rb") as key_file:
        return key_file.read()


def encrypt_password(password: str) -> str:
    key = load_key()
    cipher = Fernet(key)

    encrypted = cipher.encrypt(password.encode("utf-8"))
    return encrypted.decode("utf-8")


def decrypt_password(encrypted_password: str) -> str:
    key = load_key()
    cipher = Fernet(key)

    try:
        decrypted = cipher.decrypt(
            encrypted_password.encode("utf-8")
        )
        return decrypted.decode("utf-8")
    except InvalidToken:
        raise ValueError(
            "Invalid encrypted password or encryption key"
        )


if __name__ == "__main__":
    password = "MySecret@123"

    encrypted = encrypt_password(password)
    print("Encrypted:", encrypted)

    decrypted = decrypt_password(encrypted)
    print("Decrypted:", decrypted)

def register_user(db: Session, RegisterData):
    print("RegisterData:", RegisterData)

   
    users = db.query(register).filter(
        register.email == RegisterData.email
    ).first()

    if users:
        return {
            "isSuccess": False,
            "message": "Email already registered"
        }

    encrypted = encrypt_password(RegisterData.password)
  

    # Create new user
    new_user = register(
        email=RegisterData.email,
        password=encrypted,
        name=RegisterData.name,
        roleID=RegisterData.roleID
    )

    try:
        db.add(new_user)
        db.commit()
        db.refresh(new_user)

        return {
            "isSuccess": True,
            "message": "Registration Successful",
            "id": new_user.id,
            "email": new_user.email,
            "name": new_user.name,
            "roleID": new_user.roleID
        }

    except Exception:
        db.rollback()
        raise


def login_user(db: Session, Login):

    users = db.query(register).filter(
        register.email == Login.email
    ).first()

    # Step 1: Check whether the user exists
    if users is None:
        return {
            "isSuccess": False,
            "message": "User Not Found"
        }

    # Step 2: Decrypt password only if user exists
    decrypted = decrypt_password(users.password)

    print("Decrypted password:", decrypted)

    # Step 3: Check password
    if decrypted != Login.password:
        return {
            "isSuccess": False,
            "message": "Invalid email or password"
        }

    # Step 4: Login successful
    return {
        "isSuccess": True,
        "message": "Login Successful",
        "email": users.email,
        "name": users.name,
        "roleID": users.roleID
    }