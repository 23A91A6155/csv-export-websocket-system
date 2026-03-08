import asyncio
from fastapi import WebSocket
from app.redis_client import redis_client


async def progress_socket(websocket: WebSocket, job_id: str):
    await websocket.accept()

    pubsub = redis_client.pubsub()
    pubsub.subscribe(f"export_progress:{job_id}")

    try:
        while True:
            message = pubsub.get_message(ignore_subscribe_messages=True)

            if message:
                progress = message["data"]

                await websocket.send_json({
                    "progress": int(progress)
                })

            await asyncio.sleep(0.1)

    except Exception as e:
        print("WebSocket error:", e)

    finally:
        pubsub.close()