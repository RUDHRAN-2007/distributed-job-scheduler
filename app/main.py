
from fastapi import FastAPI
from pydantic import BaseModel
from datetime import datetime
from uuid import uuid4
from fastapi import FastAPI, HTTPException

app = FastAPI(
    title="Distributed Job Scheduler",
    description="A backend system for scheduling and executing jobs",
    version="1.0.0"
)

# Temporary storage for jobs
jobs = []

# Define the structure of incoming job data
class JobCreate(BaseModel):
    task_name: str
    scheduled_time: datetime
    email: str


# Home endpoint
@app.get("/")
def home():
    return {
        "message": "Welcome to Distributed Job Scheduler",
        "status": "Application is running"
    }


# Create a new job
@app.post("/jobs", status_code=201)
def create_job(job_data: JobCreate):

    job = {
        "id": str(uuid4()),
        **job_data.model_dump()
    }

    jobs.append(job)

    return {
        "message": "Job created successfully",
        "job": job
    }

# Get all jobs
@app.get("/jobs")
def get_jobs():
    return {
        "count": len(jobs),
        "jobs": jobs
    }

# Get a single job by ID
@app.get("/jobs/{job_id}")
def get_job(job_id: str):

    for job in jobs:
        if job["id"] == job_id:
            return job

    raise HTTPException(
        status_code=404,
        detail="Job not found"
    )