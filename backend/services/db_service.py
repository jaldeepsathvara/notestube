from database import SessionLocal
from model.video_model import VideoModel
import json

class DBService:
    @staticmethod
    def get_video_by_url(url: str):
        try:
            db = SessionLocal()
            return db.query(VideoModel).filter(VideoModel.url == url).first()
        except Exception as e:
            raise e
        finally:
            db.close()
            
    @staticmethod
    def save_video(url: str, title:str, transcript: str, notes: dict):
        db = SessionLocal()
        try:
            video = VideoModel(
                url=url,
                title=title,
                transcript=transcript,
                notes=json.dumps(notes)
            )
            db.add(video)
            db.commit()
            db.refresh(video)
            return video
        except Exception as e:
            db.rollback()
            raise e
        finally:
            db.close()

    @staticmethod
    def get_transcript_by_url(url: str):
        db = SessionLocal()
        try:
            video = db.query(VideoModel).filter(VideoModel.url == url).first()
            return video.transcript if video else None
        finally:
            db.close()

    @staticmethod
    def get_all_videos():
        db = SessionLocal()
        try:
            videos = db.query(VideoModel).all()
            return [{"id": v.id, "url": v.url, "title": v.title, "notes": json.loads(v.notes), "created_at": v.created_at} for v in videos]
        finally:
            db.close()