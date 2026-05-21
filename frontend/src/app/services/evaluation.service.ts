import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';
import { Course } from '../models/course';
import { Evaluation } from '../models/evaluation';

@Injectable({
  providedIn: 'root'
})
export class EvaluationService {
  private apiUrl = 'http://localhost:8000/api';

  constructor(private http: HttpClient) {}

  getCourses(search: string = ''): Observable<Course[]> {
    return this.http.get<Course[]>(`${this.apiUrl}/courses/?search=${search}`);
  }

  getEnrollmentsByStudent(studentId: number): Observable<any[]> {
    return this.http.get<any[]>(`${this.apiUrl}/enrollments/?student=${studentId}`);
  }

  createEvaluation(evaluation: Evaluation): Observable<Evaluation> {
    return this.http.post<Evaluation>(`${this.apiUrl}/evaluations/`, evaluation);
  }

  getTeacherReports(): Observable<any[]> {
    return this.http.get<any[]>(`${this.apiUrl}/reports/teachers/`);
  }

  getCourseReports(): Observable<any[]> {
    return this.http.get<any[]>(`${this.apiUrl}/reports/courses/`);
  }

  getCareerSemesterReports(): Observable<any[]> {
    return this.http.get<any[]>(`${this.apiUrl}/reports/career-semester/`);
  }

  getPendingEvaluations(studentId: number): Observable<any[]> {
    return this.http.get<any[]>(`${this.apiUrl}/reports/pending/?student=${studentId}`);
  }
}