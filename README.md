# 📊 PDF Report Generator

> **Генератор PDF-отчётов для консалтинговых агентств**  
> Экономит 8–10 часов на отчёт → генерирует за ≤30 секунд  
> Технологии: `FastAPI` • `Celery` • `Redis` • `Plotly` • `xhtml2pdf`


## 🚀 Возможности

- ✅ **Динамические шаблоны** — Jinja2  
- ✅ **Векторные графики** — Plotly → SVG → PDF  
- ✅ **Таблицы и разбивка по месяцам**  
- ✅ **Фоновая генерация** — Celery + Redis  
- ✅ **REST API** — готов к интеграции


## 🧪 Быстрый старт

### Требования
- Python 3.11+
- Redis
- Git (опционально)

### Установка
```
git clone https://github.com/ваш-логин/pdf-report-gen.git
cd pdf-report-gen

# Виртуальное окружение
python -m venv venv
source venv/bin/activate    # Linux/macOS
# или
venv\Scripts\activate       # Windows

# Зависимости
pip install -r requirements.txt

# Redis (в Docker)
docker run -d --name redis -p 6379:6379 redis:7-alpine

# Терминал 1: Celery Worker
celery -A celery_worker.celery_app worker --loglevel=info --pool=solo

# Терминал 2: FastAPI
uvicorn main:app --reload --port 8000
```
