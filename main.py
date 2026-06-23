from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, HttpUrl, field_validator
from typing import List, Optional
import uuid
import time

app = FastAPI(
    title="Image Analysis API",
    description="Tiny image-analysis API contract implementation",
    version="1.0.0"
)


# -------------------
# Request Model
# -------------------

class ImageAnalysisRequest(BaseModel):
    image_url: HttpUrl
    detect_faces: Optional[bool] = False
    detect_objects: Optional[bool] = True
    model_version: Optional[str] = "v1.0"

    @field_validator("image_url")
    @classmethod
    def validate_image_extension(cls, value):
        valid_extensions = (".jpg", ".jpeg", ".png", ".webp")

        if not str(value).lower().endswith(valid_extensions):
            raise ValueError(
                "Only JPG, JPEG, PNG and WEBP images are supported"
            )

        return value


# -------------------
# Response Models
# -------------------

class DetectedObject(BaseModel):
    label: str
    confidence: float


class ImageAnalysisResponse(BaseModel):
    request_id: str
    status: str
    image_url: str
    processing_time_ms: int
    objects_detected: List[DetectedObject]


# -------------------
# API Route
# -------------------

@app.post(
    "/api/v1/analyze-image",
    response_model=ImageAnalysisResponse,
    status_code=status.HTTP_200_OK
)
def analyze_image(request: ImageAnalysisRequest):

    start_time = time.time()

    # Simulated image analysis
    detected_objects = [
        {
            "label": "car",
            "confidence": 0.97
        },
        {
            "label": "person",
            "confidence": 0.94
        },
        {
            "label": "traffic light",
            "confidence": 0.89
        }
    ]

    processing_time = int((time.time() - start_time) * 1000)

    return {
        "request_id": str(uuid.uuid4()),
        "status": "success",
        "image_url": str(request.image_url),
        "processing_time_ms": processing_time,
        "objects_detected": detected_objects
    }


# -------------------
# Health Check Route
# -------------------

@app.get("/")
def home():
    return {
        "message": "Image Analysis API Running"
    }
