from sqlalchemy.orm import Session
from models.studentModel import Student



def create_student(db: Session, student):

    db_student = Student(
        StudentName=student.StudentName,
        Age=student.Age,
        Gender=student.Gender,
        Qualification=student.Qualification,
        Address=student.Address,
        ContactNumber=student.ContactNumber
    )

    print("Creating student:", db_student)
    db.add(db_student)
    db.commit()
    # db.refresh(db_student)

    return db_student
    



def get_all_students(db: Session):

    return db.query(Student).all()



def get_student(db: Session, student_id:int):

    return db.query(Student).filter(
        Student.StudentID == student_id
    ).first()



def update_student(db: Session, student_id:int, student):

    db_student = db.query(Student).filter(
        Student.StudentID == student_id
    ).first()


    if db_student:

        db_student.StudentName = student.StudentName
        db_student.Age = student.Age
        db_student.Gender = student.Gender
        db_student.Qualification = student.Qualification
        db_student.Address = student.Address
        db_student.ContactNumber = student.ContactNumber


        db.commit()
        db.refresh(db_student)


    return db_student



def delete_student(db:Session, student_id:int):

    db_student = db.query(Student).filter(
        Student.StudentID == student_id
    ).first()


    if db_student:

        db.delete(db_student)
        db.commit()


    return db_student