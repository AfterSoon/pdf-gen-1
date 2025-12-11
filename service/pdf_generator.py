# services/pdf_generator.py
import os
import io
from jinja2 import Environment, FileSystemLoader
from xhtml2pdf import pisa
from .chart_renderer import generate_revenue_chart_svg


def render_pdf(context: dict) -> bytes:
    """
    Рендерит PDF из Jinja2-шаблона + данных.
    Возвращает bytes PDF.
    """
    # Настройка Jinja2
    env = Environment(loader=FileSystemLoader("templates"))
    template = env.get_template(context.get("template_name", "default_report.html"))

    # Подготавливаем контекст
    render_context = context.copy()

    # Если есть chart_data — генерируем SVG и добавляем в контекст
    if "chart_data" in context and context["chart_data"]:
        svg = generate_revenue_chart_svg(context["chart_data"])
        render_context["revenue_chart_svg"] = svg
    else:
        render_context["revenue_chart_svg"] = ""

    # Рендер HTML
    html_content = template.render(**render_context)

    # Конвертация в PDF
    pdf_buffer = io.BytesIO()
    # Важно: encoding='utf-8', а не 'latin1'
    pisa_status = pisa.CreatePDF(
        io.StringIO(html_content),
        dest=pdf_buffer,
        encoding='utf-8'
    )

    if pisa_status.err:
        raise RuntimeError("Ошибка генерации PDF")

    return pdf_buffer.getvalue()