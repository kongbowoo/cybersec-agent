FROM python:3.12-slim

WORKDIR /app
COPY pyproject.toml README.md ./
COPY src ./src
RUN pip install --no-cache-dir .

ENV API_HOST=0.0.0.0
ENV API_PORT=8000
EXPOSE 8000

CMD ["uvicorn", "cybersec_agent.api:app", "--host", "0.0.0.0", "--port", "8000"]
