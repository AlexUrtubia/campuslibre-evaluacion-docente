import { Component, OnInit } from '@angular/core';
import { DecimalPipe } from '@angular/common';
import { BaseChartDirective } from 'ng2-charts';
import { Chart, ChartConfiguration, registerables } from 'chart.js';

import { EvaluationService } from '../../services/evaluation.service';

Chart.register(...registerables);

@Component({
  selector: 'app-reports',
  imports: [BaseChartDirective, DecimalPipe],
  templateUrl: './reports.html',
  styleUrl: './reports.css'
})
export class Reports implements OnInit {
  reports: any[] = [];
  error = '';

  barChartData: ChartConfiguration<'bar'>['data'] = {
    labels: [],
    datasets: [
      {
        data: [],
        label: 'Promedio'
      }
    ]
  };

  barChartOptions: ChartConfiguration<'bar'>['options'] = {
    responsive: true,
    maintainAspectRatio: false,
    scales: {
      y: {
        min: 0,
        max: 7,
        ticks: {
          stepSize: 1
        }
      }
    }
  };

  constructor(private evaluationService: EvaluationService) {}

  ngOnInit(): void {
    this.loadReports();
  }

  loadReports(): void {
    this.evaluationService.getCareerSemesterReports().subscribe({
      next: (data) => {
        this.reports = data;
        this.buildChart();
      },
      error: () => {
        this.error = 'No se pudieron cargar los reportes.';
      }
    });
  }

  buildChart(): void {
    const labels = this.reports.map(item =>
      `${item.career__name} ${item.year}-${item.semester}`
    );

    const values = this.reports.map(item =>
      item.average_grade ? Number(item.average_grade) : 0
    );

    this.barChartData = {
      labels,
      datasets: [
        {
          data: values,
          label: 'Promedio por carrera y semestre'
        }
      ]
    };
  }
}