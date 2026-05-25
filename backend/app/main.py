# Import FastAPI framework
from fastapi import FastAPI

# Create FastAPI app instance
app = FastAPI()

# Root API endpoint
@app.get("/")
def home():
    return {
        "message": "Dock Planning Automation System Backend Running"
    }