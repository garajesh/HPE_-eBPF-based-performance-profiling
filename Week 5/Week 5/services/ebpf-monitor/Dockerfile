FROM python:3.11-slim
WORKDIR /app
RUN pip install flask prometheus-client psutil
COPY app.py .
EXPOSE 9100
CMD ["python", "app.py"]
