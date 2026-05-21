from rest_framework import viewsets
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.db.models import Avg, Count, Q

from .models import Career, Teacher, Course, Enrollment, Evaluation
from .serializers import (
    CareerSerializer,
    TeacherSerializer,
    CourseSerializer,
    EnrollmentSerializer,
    EvaluationSerializer,
)


class CareerViewSet(viewsets.ModelViewSet):
    queryset = Career.objects.all()
    serializer_class = CareerSerializer


class TeacherViewSet(viewsets.ModelViewSet):
    queryset = Teacher.objects.all()
    serializer_class = TeacherSerializer


class CourseViewSet(viewsets.ModelViewSet):
    serializer_class = CourseSerializer

    def get_queryset(self):
        queryset = Course.objects.all()

        search = self.request.query_params.get('search')
        career = self.request.query_params.get('career')
        semester = self.request.query_params.get('semester')
        year = self.request.query_params.get('year')

        if search:
            queryset = queryset.filter(
                Q(name__icontains=search) |
                Q(code__icontains=search) |
                Q(teacher__name__icontains=search)
            )

        if career:
            queryset = queryset.filter(career_id=career)

        if semester:
            queryset = queryset.filter(semester=semester)

        if year:
            queryset = queryset.filter(year=year)

        return queryset


class EnrollmentViewSet(viewsets.ModelViewSet):
    serializer_class = EnrollmentSerializer

    def get_queryset(self):
        queryset = Enrollment.objects.all()
        student_id = self.request.query_params.get('student')

        if student_id:
            queryset = queryset.filter(student_id=student_id)

        return queryset


class EvaluationViewSet(viewsets.ModelViewSet):
    queryset = Evaluation.objects.all()
    serializer_class = EvaluationSerializer


@api_view(['GET'])
def teacher_averages(request):
    data = Teacher.objects.annotate(
        average_grade=Avg('course__enrollment__evaluation__grade'),
        total_evaluations=Count('course__enrollment__evaluation')
    ).values(
        'id',
        'name',
        'average_grade',
        'total_evaluations'
    )

    return Response(data)


@api_view(['GET'])
def course_averages(request):
    data = Course.objects.annotate(
        average_grade=Avg('enrollment__evaluation__grade'),
        total_evaluations=Count('enrollment__evaluation')
    ).values(
        'id',
        'code',
        'name',
        'teacher__name',
        'career__name',
        'semester',
        'year',
        'average_grade',
        'total_evaluations'
    )

    return Response(data)


@api_view(['GET'])
def report_by_career_semester(request):
    data = Course.objects.values(
        'career__name',
        'semester',
        'year'
    ).annotate(
        average_grade=Avg('enrollment__evaluation__grade'),
        total_evaluations=Count('enrollment__evaluation')
    ).order_by('career__name', 'year', 'semester')

    return Response(data)


@api_view(['GET'])
def pending_evaluations(request):
    student_id = request.query_params.get('student')

    queryset = Enrollment.objects.filter(evaluation__isnull=True)

    if student_id:
        queryset = queryset.filter(student_id=student_id)

    serializer = EnrollmentSerializer(queryset, many=True)
    return Response(serializer.data)