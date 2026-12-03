FROM python:3.14-slim

WORKDIR /app

COPY pyproject.toml .
RUN pip install --no-cache-dir torch==2.14.1 --index-url https://download.pytorch.org/whl/cpu
RUN pip install --no-cache-dir .

COPY febeu-chatbot/ .
COPY knowledge_base/ /app/knowledge_base/
COPY evaluation_dataset.jsonl /app/evaluation_dataset.jsonl

EXPOSE 8000

CMD [ "uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000" ]