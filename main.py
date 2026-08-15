from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {"message": "Hello, Blood Pressure Tracker!"}

@app.get("/health")
def health():
    return {"status": "ok"}
    