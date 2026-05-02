FROM medallion-pipeline-base

# Copy the specific package and shared core
COPY medallion-core ./medallion-core
COPY gold ./gold

ENV PYTHONPATH=/app/gold/src/gold:/app/medallion-core/src

EXPOSE 8003
CMD ["python", "-m", "uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8003"]
