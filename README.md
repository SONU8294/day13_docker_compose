# 🚀 Day 13 – Docker Compose Project  
Multi-Container Application using **Flask + Redis**

## 📌 Project Overview
This project demonstrates how to use **Docker Compose** to run a multi-container application.  
It includes:
- A **Flask web app** container  
- A **Redis** in-memory database container  
- A `docker-compose.yml` file that orchestrates both services  

## 📁 Project Structure
```
day13_docker_compose/
│── app/
│   ├── app.py
│   ├── requirements.txt
│   └── Dockerfile
│
└── docker-compose.yml
```

---

## 🧾 Flask App Code (`app/app.py`)
```python
from flask import Flask
import redis

app = Flask(__name__)

r = redis.Redis(host='redis', port=6379, decode_responses=True)

@app.route('/')
def home():
    r.incr('counter')
    count = r.get('counter')
    return f"Hello from Flask! Visitors Count: {count}"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
```

---

## 🐳 Dockerfile (`app/Dockerfile`)
```dockerfile
FROM python:3.10-slim
WORKDIR /app
COPY . /app
RUN pip install --no-cache-dir -r requirements.txt
EXPOSE 5000
CMD ["python", "app.py"]
```

---

## ⚙️ Docker Compose (`docker-compose.yml`)
```yaml
version: "3.9"

services:
  web:
    build: ./app
    ports:
      - "5000:5000"
    depends_on:
      - redis

  redis:
    image: redis:alpine
    ports:
      - "6379:6379"
```

---

## ▶️ Run the App
```
docker-compose up --build
```
Visit the application:

👉 http://localhost:5000

You will see the visitor counter increasing on each refresh.

---

## ⛔ Stop & Remove Containers
```
docker-compose down
```

---

## 🎉 Day 13 Completed!
