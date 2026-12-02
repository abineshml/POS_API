from fastapi import APIRouter, HTTPException
from database import SessionLocal
from schemas import workerSchema
# from controllers import workerController
from controllers import workerController

router = APIRouter()



@router.post("/CreateWorker")
def create_worker(worker:workerSchema.WorkerCreate):

    db = SessionLocal()

    try:
        print("worker123", worker)
        return workerController.create_worker(db,worker)

    finally:
        db.close()



@router.get("/GetAllWorker")
def get_all_worker():

    db = SessionLocal()

    try:
        return workerController.get_all_workers(db)

    finally:
        db.close()



@router.get("/GetWorkerById/{worker_id}")
def get_worker(worker_id:int):

    db = SessionLocal()

    try:

        worker = workerController.get_worker(
            db,
            worker_id
        )

        if worker is None:
            raise HTTPException(
                status_code=404,
                detail="Worker Not Found"
            )

        return worker

    finally:
        db.close()



@router.put("/UpdateWorker/{worker_id}")
def update_worker(
    worker_id:int,
    worker:workerSchema.WorkerUpdate
):

    db = SessionLocal()

    try:

        result = workerController.update_worker(
            db,
            worker_id,
            worker
        )


        if result is None:
            raise HTTPException(
                status_code=404,
                detail="Worker Not Found"
            )


        return result


    finally:
        db.close()



@router.delete("/DeleteWorker/{worker_id}")
def delete_worker(worker_id:int):

    db = SessionLocal()

    try:

        result = workerController.delete_worker(
            db,
            worker_id
        )


        if result is None:
            raise HTTPException(
                status_code=404,
                detail="Worker Not Found"
            )


        return {
            "message":"Worker Deleted Successfully"
        }


    finally:
        db.close()