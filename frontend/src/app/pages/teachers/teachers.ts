import { Component, OnInit } from '@angular/core';
import { DecimalPipe } from '@angular/common';
import { EvaluationService } from '../../services/evaluation.service';

@Component({
  selector: 'app-teachers',
  imports: [DecimalPipe],
  templateUrl: './teachers.html',
  styleUrl: './teachers.css'
})
export class Teachers implements OnInit {
  teachers: any[] = [];
  error = '';

  constructor(private evaluationService: EvaluationService) {}

  ngOnInit(): void {
    this.loadTeachers();
  }

  loadTeachers(): void {
    this.evaluationService.getTeacherReports().subscribe({
      next: (data) => {
        this.teachers = data;
      },
      error: () => {
        this.error = 'No se pudieron cargar los docentes.';
      }
    });
  }
}