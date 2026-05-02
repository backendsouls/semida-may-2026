FROM medallion-pipeline-base

# Copy the specific package and shared core
COPY medallion-core ./medallion-core
COPY data-handoff ./data-handoff

# Fix PYTHONPATH and execution path to match the actual structure
ENV PYTHONPATH=/app/data-handoff/src/data_handoff:/app/medallion-core/src

EXPOSE 8006
CMD ["python", "data-handoff/src/data_handoff/app.py"]
