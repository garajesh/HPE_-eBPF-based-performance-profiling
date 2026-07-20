FROM python:3.11-slim

WORKDIR /app

# Install GUI packages
RUN apt-get update && apt-get install -y \
    xvfb \
    x11vnc \
    novnc \
    websockify \
    python3-tk \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .

RUN pip install --default-timeout=300 -r requirements.txt

COPY . .

RUN chmod +x start.sh

EXPOSE 6080

CMD ["./start.sh"]
