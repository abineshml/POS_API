from fastapi import APIRouter, HTTPException, HTTPException
from database import SessionLocal
from schemas import loginSchema
from controllers import loginController

router = APIRouter()

@router.post("/Register")
def create_register(RegisterData:loginSchema.RegisterCreate):


    db = SessionLocal()
    print("RegisterData:", RegisterData)

    try:
        result = loginController.register_user(db, RegisterData)

        if not result["isSuccess"]:
            raise HTTPException(
                status_code=409,
                detail=result["message"]
            )

        return result

    finally:
        db.close()



@router.post("/LoginUser")
def create_login(Login:loginSchema.LoginCreate):
    db=SessionLocal()
  
    try:
        return loginController.login_user(db,Login)

    finally:
        db.close()