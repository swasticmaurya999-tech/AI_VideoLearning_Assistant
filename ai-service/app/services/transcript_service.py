import os
import whisper
import yt_dlp

os.environ["PATH"] += os.pathsep + r"C:\ffmpeg\bin"

class TranscriptService:

    def __init__(self):
        self.model = whisper.load_model("base")
    
    def download_video(self, url):

        ydl_opts = {
            "format": "bestaudio/best",
            "outtmpl": "downloads/%(id)s.%(ext)s",
        }

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)
            file_path = ydl.prepare_filename(info)

        return file_path

    def generate_transcript(self, video_url):

        video_path = self.download_video(video_url)

        result = self.model.transcribe(video_path)

        transcript = result["text"]

        return {
            "video_url": video_url,
            "transcript": transcript
        }


transcript_service = TranscriptService()