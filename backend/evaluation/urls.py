from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import (
    CareerViewSet,
    TeacherViewSet,
    CourseViewSet,
    EnrollmentViewSet,
    EvaluationViewSet,
    teacher_averages,
    course_averages,
    report_by_career_semester,
    pending_evaluations,
)

router = DefaultRouter()
router.register(r'careers', CareerViewSet)
router.register(r'teachers', TeacherViewSet)
router.register(r'courses', CourseViewSet, basename='courses')
router.register(r'enrollments', EnrollmentViewSet, basename='enrollments')
router.register(r'evaluations', EvaluationViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('reports/teachers/', teacher_averages),
    path('reports/courses/', course_averages),
    path('reports/career-semester/', report_by_career_semester),
    path('reports/pending/', pending_evaluations),
]