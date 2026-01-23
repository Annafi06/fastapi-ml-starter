# FastAPI ML Starter

A beginner-friendly backend project to learn how machine learning systems are exposed through APIs.

## Features
- FastAPI backend
- Health check endpoint
- PostgreSQL integration
- SQLAlchemy ORM
- Data persistence via REST API

## Tech Stack
- Python
- FastAPI
- PostgreSQL
- SQLAlchemy
- Uvicorn

## API Endpoints
- GET `/health` → Check server status
- POST `/log` → Store text data in database
- GET `/logs` → Retrieve stored records

## Machine Learning
- Text classification model
- Scikit-learn
- Model served via FastAPI
- Predictions handled through REST API

## Docker

This project can be run anywhere using Docker.

### Build the image

```bash
docker build -t fastapi-ml-api .


## How to Run
```bash
pip install -r requirements.txt
uvicorn main:app --reload
