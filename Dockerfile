FROM python:3.13-slim
WORKDIR /app
RUN pip install --no-cache-dir boto3==1.35.0
COPY app.py .
USER nobody
EXPOSE 8000
CMD ["python", "app.py"]
