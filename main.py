from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {"message": "FastAPI is working"}

@app.get("/health")
def health_check():
    return {"status": "ok"}