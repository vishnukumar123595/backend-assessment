This repository is the complete submission for the backend assessment.
This project implements an end-to-end backend data ingestion pipeline using Flask, FastAPI, PostgreSQL, and Docker Compose.

It consists of three services:
Flask Mock Server – serves paginated customer data
FastAPI Pipeline Service – ingests data and exposes APIs
PostgreSQL – persists customer records

Tech Stack :
Python 3.10, Flask (Mock API), FastAPI (Ingestion & APIs), PostgreSQL 15, SQLAlchemy, Docker & Docker Compose

Prerequisites: 
docker --version
docker-compose --version
docker-compose down -v
docker-compose up --build -d
docker ps
Sample Commands:
GET http://localhost:5000/api/health
GET http://localhost:5000/api/customers?page=1&limit=5
POST http://localhost:8000/api/ingest
GET http://localhost:8000/api/customers?page=1&limit=5
GET http://localhost:8000/api/customers/CUST001

