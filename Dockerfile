FROM python:3.11-slim

LABEL maintainer="XsiKOM DIGITAL PROJECTS"
LABEL description="X-FORTRESS - The Ultimate Cybersecurity System"
LABEL version="1.0.0"

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

RUN mkdir -p logs

EXPOSE 8501

ENV PYTHONUNBUFFERED=1
ENV XFORTRESS_SYSTEM="X-FORTRESS"
ENV XFORTRESS_POWERED_BY="XsiKOM DIGITAL PROJECTS"

CMD ["streamlit", "run", "dashboard.py", "--server.port=8501", "--server.headless=true", "--browser.gatherUsageStats=false"]