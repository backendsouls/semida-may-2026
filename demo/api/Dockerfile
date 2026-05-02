FROM medallion-pipeline-base

# Copy the specific package
COPY api ./api

ENV PYTHONPATH=/app/api/src/api

EXPOSE 8004
CMD ["python", "-m", "uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8004"]
