FROM medallion-pipeline-base

# Copy the specific package and shared core
COPY medallion-core ./medallion-core
COPY bronze ./bronze

# No 'uv sync' or 'uv run' here - dependencies are already system-wide.
# We just configure the environment to see our local packages.
ENV PYTHONPATH=/app/bronze/src/bronze:/app/medallion-core/src

EXPOSE 8001
CMD ["python", "-m", "uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8001"]
