FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY src ./src
RUN useradd -m appuser && chown -R appuser /app
USER appuser
EXPOSE 8003
CMD ["uvicorn", "src.serve:app", "--host", "0.0.0.0", "--port", "8003"]
