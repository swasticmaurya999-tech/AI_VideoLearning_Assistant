from fastapi import APIRouter
from app.controllers.transcript_controller import transcript_controller
from app.schemas.video_schema import VideoRequest

router = APIRouter()


@router.post("/transcript")
def generate_transcript(payload: VideoRequest):

    return transcript_controller.generate_transcript(payload)