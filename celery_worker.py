# celery_worker.py
import os
import uuid
from celery import Celery
from config import settings
from service.pdf_generator import render_pdf

# Инициализация Celery
celery_app = Celery(
    "pdf_generator",
    broker=settings.REDIS_URL,
    backend=settings.REDIS_URL  # чтобы можно было забирать результат
)

# Убедимся, что папка storage существует
os.makedirs(settings.STORAGE_PATH, exist_ok=True)


@celery_app.task(bind=True, name="generate_report_task")
def generate_report_task(self, report_data: dict):
    try:
        # Генерация PDF
        pdf_bytes = render_pdf(report_data)

        # Сохранение
        filename = f"report_{uuid.uuid4().hex}.pdf"
        filepath = os.path.join(settings.STORAGE_PATH, filename)

        with open(filepath, "wb") as f:
            f.write(pdf_bytes)

        # Возвращаем путь (относительно)
        return {
            "status": "success",
            "file_url": f"/storage/{filename}",
            "filename": filename
        }

    except Exception as exc:
        # Повтор при ошибке (макс. 3 раза)
        raise self.retry(exc=exc, countdown=10, max_retries=3)