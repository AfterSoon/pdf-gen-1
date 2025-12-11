# services/chart_renderer.py
import plotly.graph_objects as go
from io import BytesIO


def generate_revenue_chart_svg(chart_data: dict) -> str:
    """
    Принимает dict вида:
        {"months": ["Jan", "Feb", ...], "revenue": [1200, 1800, ...]}
    Возвращает raw SVG-строку (без <?xml ...> для вставки в HTML)
    """
    fig = go.Figure(data=[go.Bar(
        x=chart_data["months"],
        y=chart_data["revenue"],
        marker_color="#4A90E2"
    )])
    fig.update_layout(
        title="Выручка по месяцам",
        xaxis_title="Месяц",
        yaxis_title="USD",
        template="plotly_white",
        font=dict(size=12)
    )

    # Экспорт в SVG как строка
    svg_bytes: bytes = fig.to_image(format="svg", width=800, height=400)
    svg_str = svg_bytes.decode("utf-8")

    # Убираем XML-декларацию, чтобы не ломать HTML
    if svg_str.startswith("<?xml"):
        svg_str = svg_str.split("?>", 1)[-1].strip()

    return svg_str