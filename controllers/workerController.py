from sqlalchemy.orm import Session
from models.workerModel import Worker



def create_worker(db: Session, worker):
    print("worker", worker)
    db_worker = Worker(
        name=worker.name,
        age=worker.age,
        gender=worker.gender,
        qualification=worker.qualification,
        address=worker.address,
        contactNumber=worker.contactNumber
    )

    db.add(db_worker)
    db.commit()
    # db.refresh(db_student)

    return db_worker
    



def get_all_workers(db: Session):

    return db.query(Worker).all()



# def get_worker(db: Session, worker_id:int):

#     return db.query(Worker).filter(
#         Worker.name == worker_name
#     ).first()



# def update_worker(db: Session, worker_name:int, worker):

#     db_worker = db.query(worker).filter(
#         worker.name == worker_name
#     ).first()


#     if db_worker:

#         db_worker.name = worker.name
#         db_worker.age = worker.age
#         db_worker.gender = worker.gender
#         db_worker.qualification = worker.qualification
#         db_worker.address = worker.address
#         db_worker.contactNumber = worker.contactNumber


#         db.commit()
#         db.refresh(db_worker)


#     return db_worker



# def delete_worker(db:Session, worker_name:int):

#     db_worker = db.query(Worker).filter(
#         Worker.name== worker_name
#     ).first()


#     if db_worker:

#         db.delete(db_worker)
#         db.commit()


#     return db_worker