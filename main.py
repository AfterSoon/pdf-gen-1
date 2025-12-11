# main.py
import os
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
from celery.result import AsyncResult
from config import settings
from api.reports import router as reports_router
from celery_worker import celery_app

# Создаём storage при старте
os.makedirs(settings.STORAGE_PATH, exist_ok=True)

app = FastAPI(
    title="PDF Report Generator",
    description="Генератор отчётов для консалтинговых агентств (MVP)",
    version="0.1.0"
)

# CORS (для возможного фронтенда)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Подключаем роутеры
app.include_router(reports_router)


# Эндпоинт для получения статуса задачи
@app.get("/api/v1/reports/{task_id}")
async def get_report_status(task_id: str):
    task_result = AsyncResult(task_id, app=celery_app)

    if task_result.state == "PENDING":
        return {"task_id": task_id, "status": "queued"}
    elif task_result.state == "FAILURE":
        return {"task_id": task_id, "status": "failed", "error": str(task_result.info)}
    elif task_result.state == "SUCCESS":
        result = task_result.result
        return {
            "task_id": task_id,
            "status": "completed",
            "file_url": result["file_url"]
        }
    else:
        return {"task_id": task_id, "status": task_result.state}


# Эндпоинт для скачивания PDF
@app.get("/storage/{filename}")
async def download_report(filename: str):
    filepath = os.path.join(settings.STORAGE_PATH, filename)
    if not os.path.exists(filepath):
        raise HTTPException(status_code=404, detail="Файл не найден")
    return FileResponse(filepath, media_type="application/pdf", filename=filename)


# Health-check
@app.get("/health")
async def health_check():
    return {"status": "ok", "redis": settings.REDIS_URL}