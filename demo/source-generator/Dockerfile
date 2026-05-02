FROM medallion-pipeline-base

# Copy the specific package
COPY source-generator ./source-generator

ENV PYTHONPATH=/app/source-generator/src/source_generator

EXPOSE 8005
CMD ["python", "-m", "uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8005"]
