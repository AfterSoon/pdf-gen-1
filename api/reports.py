# api/reports.py
from fastapi import APIRouter, BackgroundTasks
from datetime import datetime
from celery_worker import generate_report_task
from models import ReportRequest, ReportResponse

router = APIRouter(prefix="/api/v1", tags=["reports"])

@router.post("/reports", response_model=ReportResponse)
async def create_report(
    request: ReportRequest,
    background_tasks: BackgroundTasks
):
    # Добавляем текущее время для шаблона
    task_data = request.dict()
    task_data["now"] = datetime.now()

    # Отправляем задачу в Celery
    task = generate_report_task.delay(task_data)

    return ReportResponse(
        task_id=task.id,
        status="queued",
        message="Отчёт поставлен в очередь. Генерация займёт ~30 сек."
    )