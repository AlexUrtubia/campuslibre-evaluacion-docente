import { Component, OnInit } from '@angular/core';
import { FormsModule } from '@angular/forms';
import { EvaluationService } from '../../services/evaluation.service';

@Component({
  selector: 'app-courses',
  imports: [FormsModule],
  templateUrl: './courses.html',
  styleUrl: './courses.css'
})
export class Courses implements OnInit {
  studentId = 1;

  enrollments: any[] = [];
  pendingEvaluations: any[] = [];

  search = '';
  error = '';
  success = '';

  evaluationForms: {
    [key: number]: {
      grade: number | null;
      comment: string;
    }
  } = {};

  constructor(private evaluationService: EvaluationService) {}

  ngOnInit(): void {
    this.loadEnrollments();
    this.loadPendingEvaluations();
  }

  loadEnrollments(): void {
    this.evaluationService.getEnrollmentsByStudent(this.studentId).subscribe({
      next: (data) => {
        this.enrollments = data;

        this.enrollments.forEach((enrollment) => {
          this.evaluationForms[enrollment.id] = {
            grade: null,
            comment: ''
          };
        });
      },
      error: () => {
        this.error = 'No se pudieron cargar los cursos inscritos.';
      }
    });
  }

  loadPendingEvaluations(): void {
    this.evaluationService.getPendingEvaluations(this.studentId).subscribe({
      next: (data) => {
        this.pendingEvaluations = data;
      },
      error: () => {
        this.error = 'No se pudieron cargar las evaluaciones pendientes.';
      }
    });
  }

  isPending(enrollmentId: number): boolean {
    return this.pendingEvaluations.some(item => item.id === enrollmentId);
  }

  submitEvaluation(enrollmentId: number): void {
    this.error = '';
    this.success = '';

    const form = this.evaluationForms[enrollmentId];

    if (!form.grade || form.grade < 1 || form.grade > 7) {
      this.error = 'La nota debe estar entre 1 y 7.';
      return;
    }

    if (!form.comment.trim()) {
      this.error = 'El comentario es obligatorio.';
      return;
    }

    const evaluation = {
      enrollment: enrollmentId,
      grade: form.grade,
      comment: form.comment
    };

    this.evaluationService.createEvaluation(evaluation).subscribe({
      next: () => {
        this.success = 'Evaluación registrada correctamente.';
        this.loadEnrollments();
        this.loadPendingEvaluations();
      },
      error: () => {
        this.error = 'No se pudo registrar la evaluación. Puede que este curso ya esté evaluado.';
      }
    });
  }
  get filteredEnrollments(): any[] {
  const value = this.search.toLowerCase().trim();

  if (!value) {
    return this.enrollments;
  }

  return this.enrollments.filter(enrollment =>
    enrollment.course.name.toLowerCase().includes(value) ||
    enrollment.course.code.toLowerCase().includes(value) ||
    enrollment.course.teacher_name.toLowerCase().includes(value)
  );
}
}