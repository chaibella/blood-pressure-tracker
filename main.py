import os
from datetime import datetime
from typing import Optional

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException, Request
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel
from starlette.responses import Response
from supabase import create_client


app = FastAPI()
templates = Jinja2Templates(directory="templates")

# Local development only. Production uses host environment variables.
load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

supabase = create_client(SUPABASE_URL, SUPABASE_KEY)


class BloodPressureReading(BaseModel):
    systolic: int
    diastolic: int
    pulse: Optional[int] = None


class StoredBloodPressureReading(BaseModel):
    id: int
    created_at: datetime
    systolic: int
    diastolic: int
    pulse: Optional[int] = None


@app.get("/")
def root(request: Request) -> Response:
    return templates.TemplateResponse(
        request=request,
        name="index.html"
    )

@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/readings")
def get_readings() -> list[StoredBloodPressureReading]:
    response = supabase.table("blood_pressure").select("*").execute()
    stored_readings = [StoredBloodPressureReading(**v) for v in response.data]
    return stored_readings


@app.get("/readings/{id}")
def get_reading(id: int) -> StoredBloodPressureReading:
    response = supabase.table("blood_pressure").select("*").eq("id", id).execute()

    if not response.data:
        raise HTTPException(status_code=404, detail="Reading not found")

    stored_reading = StoredBloodPressureReading(**response.data[0])
    return stored_reading


@app.post("/readings")
def create_reading(reading: BloodPressureReading) -> StoredBloodPressureReading:
    response = supabase.table("blood_pressure").insert(reading.model_dump()).execute()
    stored_reading = StoredBloodPressureReading(**response.data[0])
    return stored_reading
