# CSV Export System with Real-Time Progress (FastAPI + Redis + WebSockets)

## Overview

This project implements a backend service that performs **large CSV exports while providing real-time progress updates** to a frontend dashboard using **WebSockets**.

The system simulates a common feature used in SaaS analytics platforms where users export large datasets and monitor the progress live.

The architecture combines:

* **FastAPI** for the API server
* **PostgreSQL** for storing user data
* **Redis Pub/Sub** for progress messaging
* **WebSockets** for real-time updates
* **Docker Compose** for running the full stack

---

# System Architecture

Frontend (HTML + JavaScript)
│
│ WebSocket Connection
▼
FastAPI Backend
│
│ Redis Pub/Sub
▼
Background Export Worker
│
▼
PostgreSQL Database (100k users)
│
▼
CSV Export File

---

# Features

* Export large datasets to CSV
* Real-time progress updates
* WebSocket live dashboard
* Redis Pub/Sub messaging
* Background export worker
* Docker multi-service setup
* Automatic database seeding with 100,000 records

---

# Tech Stack

Backend

* FastAPI
* Python

Database

* PostgreSQL

Messaging

* Redis Pub/Sub

Realtime Communication

* WebSockets

Containerization

* Docker
* Docker Compose

Frontend

* HTML
* JavaScript

---

# Project Structure

```
csv-export-websocket-system
│
├── app
│   ├── main.py
│   ├── api.py
│   ├── websocket.py
│   ├── database.py
│   ├── models.py
│   ├── redis_client.py
│   └── exporter.py
│
├── frontend
│   └── index.html
│
├── seeds
│   └── seed.sql
│
├── docker-compose.yml
├── Dockerfile
├── requirements.txt
└── README.md
```

---

# Setup Instructions

## 1. Clone the repository

```
git clone <your-repo-url>
cd csv-export-websocket-system
```

---

## 2. Start the system

Run the entire stack using Docker:

```
docker-compose up --build
```

This will start:

* FastAPI server
* PostgreSQL database
* Redis server

---

# Database Seeding

When PostgreSQL starts, the `seed.sql` script automatically:

* Creates a `users` table
* Inserts **100,000 users**

Verification query:

```
SELECT COUNT(*) FROM users;
```

---

# API Endpoints

### Start Export

```
POST /export
```

Response

```
{
 "job_id": "uuid",
 "status": "processing"
}
```

---

### Get Export Status

```
GET /export/{job_id}
```

Response

```
{
 "status": "processing",
 "progress": 45
}
```

---

### Health Check

```
GET /health
```

---

# WebSocket Endpoint

```
ws://localhost:8080/ws/{job_id}
```

The WebSocket streams real-time progress updates.

Example message:

```
{
 "progress": 73
}
```

---

# Frontend Dashboard

Open:

```
http://localhost:8080/dashboard
```

The dashboard allows users to:

* Start an export
* Monitor live progress
* Download the CSV file after completion

---

# Export Workflow

1. User clicks **Export Users CSV**
2. Backend creates a new export job
3. Background worker processes the export
4. Redis publishes progress updates
5. WebSocket sends updates to the frontend
6. Progress bar updates live
7. CSV file becomes available for download

---

# Running Locally (Without Docker)

Install dependencies:

```
pip install -r requirements.txt
```

Run the API:

```
uvicorn app.main:app --reload
```

---

# Possible Improvements

Future enhancements may include:

* Streaming CSV exports for very large datasets
* Persistent job storage in PostgreSQL
* Distributed workers using Celery or RQ
* Authentication and user-specific exports
* Progress tracking with job history

---

# Conclusion

This project demonstrates how to build a **real-time export system** commonly used in modern SaaS platforms. It integrates asynchronous processing, WebSocket communication, and containerized services to deliver a scalable backend architecture.
