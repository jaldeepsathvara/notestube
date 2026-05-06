import { Component, ChangeDetectorRef } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { Api } from '../../services/api';

@Component({
  selector: 'app-qa',
  imports: [CommonModule, FormsModule],
  templateUrl: './qa.html',
  styleUrl: './qa.css',
  standalone: true,
})
export class Qa {
  url: string = '';
  question: string = '';
  answer: string[] = [];
  isLoading: boolean = false;
  errorMessage: string = '';

  constructor(private api: Api, private cdr: ChangeDetectorRef) {}
  askQuestion() {
    this.isLoading = true;
    this.errorMessage = '';

    this.api.askQuestion(this.url, this.question).subscribe({
      next: (response) => {
        this.answer = response.answer.answer;
        this.isLoading = false;
        this.cdr.detectChanges();  // ← forces view to sync
      },
      error: (err) => {
        this.errorMessage = 'Failed to ask question. Please try again.';
        this.isLoading = false;
        this.cdr.detectChanges();
      }
    });
  }
}
