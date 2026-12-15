FROM python:3.8-slim

WORKDIR /app

RUN pip install --no-cache-dir flask redis prometheus-flask-exporter


COPY . .


EXPOSE 5005

CMD ["python", "app.py"]