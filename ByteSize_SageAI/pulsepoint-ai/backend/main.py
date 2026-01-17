from fastapi import FastAPI, UploadFile, File, BackgroundTasks, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel
import shutil
import os
import asyncio
from typing import List, Optional
import utils
from dotenv import load_dotenv

load_dotenv()

# Initialize App
app = FastAPI(title="PulsePoint AI Backend")

# CORS (Allow everything for local dev)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# In-memory storage for job status (Use Redis/DB in production)
jobs = {}

class JobStatus(BaseModel):
    job_id: str
    status: str
    message: Optional[str] = None
    clips: List[str] = []

import transcription
import clipper

async def process_video_task(job_id: str, file_path: str):
    """
    Background task to process the video.
    """
    try:
        jobs[job_id]["status"] = "processing"
        jobs[job_id]["message"] = "Transcribing video..."
        
        # 1. Transcribe
        transcript = transcription.transcribe_video(file_path)
        
        # IMPORTANT: Use actual video duration for clipping, NOT transcript duration
        # (The transcript might be shorter or Mocked)
        duration = clipper.get_video_duration(file_path)
        
        jobs[job_id]["message"] = "Analyzing content..."
        # MVP: Create 3 clips at fixed intervals (20%, 50%, 80%)
        # Clip length: 30 seconds (or less if video is short)
        clip_duration = 30
        points = [0.2, 0.5, 0.8]
        
        data_clips = []
        
        if duration < clip_duration:
            # Short video, just one clip
            intervals = [(0, duration)]
        else:
            intervals = []
            for p in points:
                start = (duration * p) - (clip_duration / 2)
                if start < 0: start = 0
                end = start + clip_duration
                if end > duration: 
                    end = duration
                    start = end - clip_duration
                intervals.append((start, end))

        jobs[job_id]["message"] = "Generating clips..."
        
        generated_filenames = []
        
        for i, (start, end) in enumerate(intervals):
            output_filename = f"{job_id}_clip_{i+1}.mp4"
            output_path = utils.get_file_path(output_filename, utils.OUTPUT_DIR)
            
            clipper.create_clip(file_path, start, end, output_path)
            generated_filenames.append(output_filename)
        
        jobs[job_id]["status"] = "completed"
        jobs[job_id]["message"] = "Processing complete"
        jobs[job_id]["clips"] = generated_filenames
        
        utils.logger.info(f"Job {job_id} completed successfully.")
        
    except Exception as e:
        utils.logger.error(f"Job {job_id} failed: {e}")
        jobs[job_id]["status"] = "failed"
        jobs[job_id]["message"] = str(e)


@app.post("/upload", response_model=JobStatus)
async def upload_video(background_tasks: BackgroundTasks, file: UploadFile = File(...)):
    """Upload a video file and start processing."""
    try:
        job_id = utils.generate_job_id()
        file_extension = file.filename.split(".")[-1]
        filename = f"{job_id}.{file_extension}"
        file_path = utils.get_file_path(filename, utils.UPLOAD_DIR)

        # Save file
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
            
        # Initialize job status
        jobs[job_id] = {
            "job_id": job_id,
            "status": "queued",
            "message": "Upload waiting for processing",
            "clips": []
        }
        
        # Start background task
        background_tasks.add_task(process_video_task, job_id, file_path)
        
        return jobs[job_id]

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/status/{job_id}", response_model=JobStatus)
async def get_status(job_id: str):
    """Get the current status of a processing job."""
    if job_id not in jobs:
        raise HTTPException(status_code=404, detail="Job not found")
    return jobs[job_id]

@app.get("/results/{job_id}", response_model=JobStatus)
async def get_results(job_id: str):
    """Get the results of a completed job."""
    if job_id not in jobs:
        raise HTTPException(status_code=404, detail="Job not found")
    return jobs[job_id]

@app.get("/download/{filename}")
async def download_file(filename: str):
    """Download a processed clip."""
    file_path = utils.get_file_path(filename, utils.OUTPUT_DIR)
    if not os.path.exists(file_path):
        # For testing purposes, if file doesn't exist, return a placeholder or error
        # In real app, actual files will be generated.
        raise HTTPException(status_code=404, detail="File not found")
    return FileResponse(file_path)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
