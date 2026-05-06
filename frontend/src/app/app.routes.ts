import { Routes } from '@angular/router';
import { Video } from './components/video/video';
import { Qa } from './components/qa/qa';
import { History } from './components/history/history';

export const routes: Routes = [
  { path: '', redirectTo: 'video', pathMatch: 'full' },
  { path: 'video', component: Video },
  { path: 'qa', component: Qa },
  { path: 'history', component: History },
];