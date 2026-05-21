from rest_framework import serializers
from .models import Career, Student, Teacher, Course, Enrollment, Evaluation


class CareerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Career
        fields = '__all__'


class TeacherSerializer(serializers.ModelSerializer):
    class Meta:
        model = Teacher
        fields = '__all__'


class CourseSerializer(serializers.ModelSerializer):
    teacher_name = serializers.CharField(source='teacher.name', read_only=True)
    career_name = serializers.CharField(source='career.name', read_only=True)

    class Meta:
        model = Course
        fields = '__all__'


class EnrollmentSerializer(serializers.ModelSerializer):
    course = CourseSerializer(read_only=True)

    class Meta:
        model = Enrollment
        fields = '__all__'


class EvaluationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Evaluation
        fields = '__all__'

    def validate_grade(self, value):
        if value < 1 or value > 7:
            raise serializers.ValidationError("La nota debe estar entre 1 y 7.")
        return value

    def validate_comment(self, value):
        if not value.strip():
            raise serializers.ValidationError("El comentario es obligatorio.")
        return value