import os
import uuid
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("PulsePoint-Backend")

UPLOAD_DIR = "../uploads"
OUTPUT_DIR = "../outputs"

# Ensure directories exist
os.makedirs(UPLOAD_DIR, exist_ok=True)
os.makedirs(OUTPUT_DIR, exist_ok=True)

def generate_job_id() -> str:
    """Generate a unique job ID."""
    return str(uuid.uuid4())

def get_file_path(filename: str, directory: str) -> str:
    """Get absolute path for a file in a specific directory."""
    return os.path.abspath(os.path.join(directory, filename))
