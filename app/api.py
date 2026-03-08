import uuid
import time
import threading
from fastapi import APIRouter
from app.redis_client import redis_client
from app.exporter import export_users_to_csv

router = APIRouter()

export_jobs = {}


def run_export(job_id):

    for i in range(1, 101):

        time.sleep(0.05)

        export_jobs[job_id]["progress"] = i

        redis_client.publish(
            f"export_progress:{job_id}",
            i
        )

    file_path = export_users_to_csv()

    export_jobs[job_id]["status"] = "completed"
    export_jobs[job_id]["file"] = file_path


@router.post("/export")
def create_export_job():

    job_id = str(uuid.uuid4())

    export_jobs[job_id] = {
        "status": "processing",
        "progress": 0
    }

    # run export in background
    thread = threading.Thread(target=run_export, args=(job_id,))
    thread.start()

    return {
        "job_id": job_id,
        "status": "processing"
    }


@router.get("/export/{job_id}")
def get_export_status(job_id: str):

    job = export_jobs.get(job_id)

    if not job:
        return {"error": "job not found"}

    return job