import os

from dotenv import load_dotenv
from fastapi import FastAPI
from supabase import create_client

app = FastAPI()

# Local development only. Production uses host environment variables.
load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

@app.get("/")
def root():
    return {"message": "Hello, Blood Pressure Tracker!"}

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/readings")
def readings():
    response = supabase.table("blood_pressure").select("*").execute()
    return response.data