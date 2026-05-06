from urllib.parse import urlparse, parse_qs
from youtube_transcript_api import YouTubeTranscriptApi
import re

class TranscriptService:

    @staticmethod
    def extract_video_id(url: str) -> str:
        patterns = [
            r'(?:v=)([a-zA-Z0-9_-]{11})',           # ?v=VIDEO_ID
            r'(?:youtu\.be/)([a-zA-Z0-9_-]{11})',    # youtu.be/VIDEO_ID
            r'(?:embed/)([a-zA-Z0-9_-]{11})',         # /embed/VIDEO_ID
            r'(?:shorts/)([a-zA-Z0-9_-]{11})',        # /shorts/VIDEO_ID
            r'youtube\.com/([a-zA-Z0-9_-]{11})',      # youtube.com/VIDEO_ID
        ]
        for pattern in patterns:
            match = re.search(pattern, url)
            if match:
                return match.group(1)
        raise ValueError(f"Could not extract video ID from URL: {url}")

    @staticmethod
    def normalize_url(url: str) -> str:
        video_id = TranscriptService.extract_video_id(url)
        return f"https://www.youtube.com/watch?v={video_id}"

    @staticmethod
    def get_transcript(url: str) -> str:
        try:
            video_id = TranscriptService.extract_video_id(url)
            ytt = YouTubeTranscriptApi()
            transcript_list = ytt.list(video_id)
            transcript = transcript_list.find_transcript(['en', 'hi', 'en-US']).fetch()
            return " ".join([entry.text for entry in transcript])
        except Exception as e:
            raise ValueError(f"Transcript fetch failed: {str(e)}")

    @staticmethod
    def clean_transcript(transcript: str) -> str:
        cleaned = re.sub(r'\[.*?\]', '', transcript)
        cleaned = re.sub(r'\b(uh|um)\b', '', cleaned)
        return cleaned.strip()