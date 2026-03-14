from app.services.transcript_service import transcript_service
from app.schemas.video_schema import VideoRequest

class TranscriptController:

    def generate_transcript(self, payload: VideoRequest):

        video_url = payload.video_url

        result = transcript_service.generate_transcript(video_url)

        return result


transcript_controller = TranscriptController()