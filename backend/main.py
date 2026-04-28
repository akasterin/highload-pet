from fastapi import FastAPI
import os
import socket

app = FastAPI()

@app.get("/")
async def read_root():
    return {
        "message": "Highload node active",
        "hostname": socket.gethostname(),
        "worker_id": os.getpid()
    }

@app.get("/heavy")
async def heavy_task():
    # Имитация сложной задачи: считаем сумму квадратов
    result = sum(i**2 for i in range(10**6))
    return {"result": "done", "host": socket.gethostname()}