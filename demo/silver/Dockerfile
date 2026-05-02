FROM medallion-pipeline-base

# Copy the specific package and shared core
COPY medallion-core ./medallion-core
COPY silver ./silver

ENV PYTHONPATH=/app/silver/src/silver:/app/medallion-core/src

EXPOSE 8002
CMD ["python", "-m", "uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8002"]
