from fastapi.responses import FileResponse
from fastapi import FastAPI, WebSocket
from app.database import SessionLocal
from app.models import User
from app.api import router as api_router
from app.websocket import progress_socket

app = FastAPI()

app.include_router(api_router)


@app.get("/")
def root():
    return {"message": "CSV Export Service Running"}


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/users/count")
def user_count():
    db = SessionLocal()
    count = db.query(User).count()
    db.close()
    return {"users": count}


# Dashboard page
@app.get("/dashboard")
def dashboard():
    return FileResponse("frontend/index.html")


# WebSocket endpoint
@app.websocket("/ws/{job_id}")
async def websocket_endpoint(websocket: WebSocket, job_id: str):
    await progress_socket(websocket, job_id)



@app.get("/download")
def download_csv():
    return FileResponse(
        "users_export.csv",
        media_type="text/csv",
        filename="users_export.csv"
    )