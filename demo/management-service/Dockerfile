FROM medallion-pipeline-base

# Copy the specific package
COPY management-service ./management-service

ENV PYTHONPATH=/app/management-service/src

EXPOSE 8000
CMD ["sh", "-c", "python management-service/src/management_service/manage.py migrate --noinput && python management-service/src/management_service/manage.py runserver 0.0.0.0:8000"]
