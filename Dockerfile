FROM python:3.12-slim
WORKDIR /app
COPY rechner.py app.py ./
CMD ["python", "app.py"]