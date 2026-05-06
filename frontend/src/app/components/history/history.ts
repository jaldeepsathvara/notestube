import { Component, ChangeDetectorRef } from '@angular/core';
import { CommonModule } from '@angular/common';
import { OnInit } from '@angular/core';
import { Api, VideoRecord } from '../../services/api';

@Component({
  selector: 'app-history',
  imports: [CommonModule],
  templateUrl: './history.html',
  styleUrl: './history.css',
  standalone: true,
})

export class History implements OnInit {
  videos: (VideoRecord & { show?: boolean })[] = [];
  isLoading: boolean = false;
  errorMessage: string = '';

  constructor(private api: Api, private cdr: ChangeDetectorRef) {}

  ngOnInit() {
    this.loadVideos();
  }

  loadVideos() {
    this.isLoading = true;
    this.errorMessage = '';

    this.api.getVideos().subscribe({
      next: (response) => {
        this.videos = response.videos;
        this.isLoading = false;
        this.cdr.detectChanges();
      },
      error: (err) => {
        this.errorMessage = 'Failed to load videos. Please try again.';
        this.isLoading = false;
        this.cdr.detectChanges();
      }
    });
  }

  parseNotes(notes: string): any {
    try {
      return typeof notes === 'string' ? JSON.parse(notes) : notes;
    } catch {
      return {};
    }
  }
}
