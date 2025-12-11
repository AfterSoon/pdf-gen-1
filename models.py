from pydantic import BaseModel
from typing import Dict, Optional, List

class ChartData(BaseModel):
    months: List[str]
    revenue: List[float]

class ReportRequest(BaseModel):
    client_name: str
    month: str
    revenue: float
    chart_data: Optional[ChartData] = None
    template_name: str = "default_report.html"

class ReportResponse(BaseModel):
    task_id: str
    status: str
    message: str