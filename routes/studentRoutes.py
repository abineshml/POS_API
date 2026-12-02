from fastapi import APIRouter, HTTPException
from database import SessionLocal
from schemas import studentSchema
from controllers import studentController


router = APIRouter()



@router.post("/CreateStudent")
def create_student(student:studentSchema.StudentCreate):

    db = SessionLocal()

    try:
        return studentController.create_student(db,student)

    finally:
        db.close()



@router.get("/GetAllStudents")
def get_all_students():

    db = SessionLocal()

    try:
        return studentController.get_all_students(db)

    finally:
        db.close()



@router.get("/GetStudentById/{student_id}")
def get_student(student_id:int):

    db = SessionLocal()

    try:

        student = studentController.get_student(
            db,
            student_id
        )

        if student is None:
            raise HTTPException(
                status_code=404,
                detail="Student Not Found"
            )

        return student

    finally:
        db.close()



# @router.put("/UpdateStudent/{student_id}")
# def update_student(
#     student_id:int,
#     student:studentSchema.StudentUpdate
# ):

#     db = SessionLocal()

#     try:

#         result = studentController.update_student(
#             db,
#             student_id,
#             student
#         )


#         if result is None:
#             raise HTTPException(
#                 status_code=404,
#                 detail="Student Not Found"
#             )


#         return result


#     finally:
#         db.close()



# @router.delete("/DeleteStudent/{student_id}")
# def delete_student(student_id:int):

#     db = SessionLocal()

#     try:

#         result = studentController.delete_student(
#             db,
#             student_id
#         )


#         if result is None:
#             raise HTTPException(
#                 status_code=404,
#                 detail="Student Not Found"
#             )


#         return {
#             "message":"Student Deleted Successfully"
#         }


#     finally:
#         db.close()