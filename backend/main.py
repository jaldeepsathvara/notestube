from http.client import HTTPException
import json
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from services.transcript_service import TranscriptService
from services.summarizer import SummarizerService
from services.db_service import DBService
from services.qa_service import QaService
import yt_dlp

app = FastAPI()

#allow angular frontend to call this api
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:4200"],
    allow_methods=["*"],
    allow_headers=["*"],
    allow_credentials=True,
)

class VideoMetadataService:
    @staticmethod
    def get_title(url: str):
        try:
            ydl_opts = {
                "quiet": True,
                "skip_download": True,
            }

            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(url, download=False)
                return info.get("title", "No title")

        except Exception as e:
            print("yt-dlp error:", e)
            return "Unknown title"
            
class VideoRequest(BaseModel):
    url: str

class QuestionRequest(BaseModel):
    url: str
    question: str

@app.post("/process-video")
def process_video(request: VideoRequest):
    # Normalize URL first
    try:
        normalized_url = TranscriptService.normalize_url(request.url)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

    # Use normalized URL for all DB operations
    existing = DBService.get_video_by_url(url=normalized_url)
    if existing:
        return {
            "success": True,
            "title": existing.title,
            "message": f"Video '{existing.title}' loaded from cache.",
            "notes": json.loads(existing.notes)
        }

    title = VideoMetadataService.get_title(normalized_url)
    transcript = TranscriptService.get_transcript(normalized_url)
    cleaned_transcript = TranscriptService.clean_transcript(transcript)
    notes = SummarizerService.generate_notes(cleaned_transcript)

    DBService.save_video(
        url=normalized_url,
        title=title,
        transcript=cleaned_transcript,
        notes=notes
    )

    return {
        "success": True,
        "title": title,
        "message": f"Video '{title}' has been processed.",
        "notes": notes
    }

@app.get("/")
def root():
    return {"success": True, "message": "Welcome to the Video Processing API!"}
    
@app.post("/ask-question")
def ask_question(request: QuestionRequest):
    normalized_url = TranscriptService.normalize_url(request.url)
    transcript = DBService.get_transcript_by_url(normalized_url)
    if not transcript:
        return {"success": False, "message": "Transcript not found for the provided URL."}
    return {"success": True, "answer": QaService.answer_question(transcript, request.question)}

@app.get("/videos")
def fetch_all_videos():
    videos = DBService.get_all_videos()
    if not videos:
        return {"success": False, "message": "No videos found in the database."}
    return {"success": True, "videos": videos}