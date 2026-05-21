import { Routes } from '@angular/router';
import { Courses } from './pages/courses/courses';
import { Teachers } from './pages/teachers/teachers';
import { Reports } from './pages/reports/reports';

export const routes: Routes = [
  {
    path: '',
    redirectTo: 'courses',
    pathMatch: 'full'
  },
  {
    path: 'courses',
    component: Courses
  },
  {
    path: 'teachers',
    component: Teachers
  },
  {
    path: 'reports',
    component: Reports
  }
];