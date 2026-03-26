# Backend Developer Technical Assessment

## 🚀 Overview

This project implements a **data pipeline** using Docker with three services:

- **Flask API** → Mock customer data server  
- **FastAPI** → Data ingestion and query service  
- **PostgreSQL** → Persistent data storage  

### 🔄 Data Flow

Flask API → FastAPI Ingestion → PostgreSQL → API Response

---

## 📁 Project Structure

```
project-root/
├── docker-compose.yml
├── README.md

├── mock-server/
│   ├── app.py
│   ├── data/customers.json
│   ├── Dockerfile
│   └── requirements.txt

└── pipeline-service/
    ├── main.py
    ├── database.py
    ├── models_customer.py
    ├── services_ingestion.py
    ├── Dockerfile
    └── requirements.txt
```

---

## ⚙️ Prerequisites

- Docker Desktop (running)
- Docker Compose
- Python 3.10+ (optional)

---

## 🐳 Running the Application

```bash
docker compose up -d --build
```

```bash
docker ps
```

---

## 🧪 API Testing

### Flask

GET http://localhost:5000/api/customers?page=1&limit=5  
GET http://localhost:5000/api/customers/{id}  
GET http://localhost:5000/api/health  

---

### FastAPI

Swagger UI: http://localhost:8000/docs  

---

### Ingest

```bash
curl -X POST http://localhost:8000/api/ingest
```

---

### Fetch

GET http://localhost:8000/api/customers?page=1&limit=5  
GET http://localhost:8000/api/customers/{id}  

---

## 🧠 Features

- Pagination
- Upsert logic
- Dockerized services
- SQLAlchemy ORM

---

## 🔄 Reset

```bash
docker compose down -v
docker compose up -d --build
```

---

## ✅ Checklist

- Services run
- APIs working
- Data ingestion successful

---

## 👨‍💻 Author

Assessment Submission
