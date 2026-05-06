import { Component, ChangeDetectorRef } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { Api, ProcessVideoResponse } from '../../services/api';  // ✅ import type

@Component({
  selector: 'app-video',
  imports: [CommonModule, FormsModule],
  templateUrl: './video.html',
  styleUrl: './video.css',
  standalone: true,
})
export class Video {
  url: string = '';
  notes: string[] = [];
  isLoading: boolean = false;
  errorMessage: string = '';
  videoTitle: string = '';
  detailedNotes: string = '';
  importantConcepts: string[] = [];
  loadingStep: number = 0;
  private stepInterval: any;

  constructor(private api: Api, private cdr: ChangeDetectorRef) {}

  processVideo() {
    if (!this.url) return;
    this.isLoading = true;
    this.errorMessage = '';
    this.clearResults();           // ✅ now defined below
    this.startLoadingSteps();

    this.api.processVideo(this.url).subscribe({
      next: (response) => {
        this.displayResults(response);   // ✅ use helper
        this.isLoading = false;
        this.cdr.detectChanges();
      },
      error: (err) => {
        this.stopLoadingSteps();         // ✅ stop steps on error too
        this.errorMessage = 'Failed to process video. Please try again.';
        this.isLoading = false;
        this.cdr.detectChanges();
      }
    });
  }

  private clearResults() {             // ✅ added
    this.videoTitle = '';
    this.notes = [];
    this.detailedNotes = '';
    this.importantConcepts = [];
  }

  private startLoadingSteps() {
    this.loadingStep = 1;
    this.stepInterval = setInterval(() => {
      if (this.loadingStep < 3) this.loadingStep++;
    }, 8000);
  }

  private stopLoadingSteps() {
    clearInterval(this.stepInterval);
    this.loadingStep = 0;
  }

  private displayResults(response: ProcessVideoResponse) {  // ✅ type now imported
    this.stopLoadingSteps();
    this.videoTitle = response.title;
    this.notes = response.notes.summary;
    this.detailedNotes = response.notes.detailed_notes;
    this.importantConcepts = response.notes.important_concepts;
  }
}