FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt
COPY src ./src
EXPOSE 8000
USER 65532:65532
CMD ["uvicorn", "src.rag_app.main:app", "--host", "0.0.0.0", "--port", "8000"]
