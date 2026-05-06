import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';

export interface VideoRecord {
  video_id: string;
  title: string;
  url: string;
  notes: {
    summary: string[];
    detailed_notes: string;
    important_concepts: string[];
  };
  created_at: string;
}

export interface AskQuestionResponse {
  answer: {
    answer: string[];
  };
  question: string;
}

export interface ProcessVideoResponse {
  success: boolean;
  title: string;
  message: string;
  cleaned_transcript: string;
  notes: {
    summary: string[];
    detailed_notes: string;
    important_concepts: string[];
  };
}

@Injectable({
  providedIn: 'root',
})

export class Api {
  private baseUrl = 'http://localhost:8000';

  constructor(private http: HttpClient) {}

  processVideo(url: string): Observable<ProcessVideoResponse> {
    return this.http.post<ProcessVideoResponse>(`${this.baseUrl}/process-video`, { url })
  }

  askQuestion(url: string, question: string): Observable<AskQuestionResponse> {
    return this.http.post<AskQuestionResponse>(`${this.baseUrl}/ask-question`, { url, question })
  }

  getVideos(): Observable<{ videos: VideoRecord[] }> {
    return this.http.get<{ videos: VideoRecord[] }>(`${this.baseUrl}/videos`);
  }
}
