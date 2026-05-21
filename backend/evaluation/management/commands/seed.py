from django.core.management.base import BaseCommand
from django.db import connection
from evaluation.models import Career, Student, Teacher, Course, Enrollment, Evaluation

class Command(BaseCommand):
    help = 'Carga datos iniciales de prueba para CampusLibre'

    def handle(self, *args, **kwargs):
        self.stdout.write('Eliminando datos anteriores...')

        Evaluation.objects.all().delete()
        Enrollment.objects.all().delete()
        Course.objects.all().delete()
        Student.objects.all().delete()
        Teacher.objects.all().delete()
        Career.objects.all().delete()

        with connection.cursor() as cursor:
            cursor.execute("DELETE FROM sqlite_sequence WHERE name='evaluation_evaluation'")
            cursor.execute("DELETE FROM sqlite_sequence WHERE name='evaluation_enrollment'")
            cursor.execute("DELETE FROM sqlite_sequence WHERE name='evaluation_course'")
            cursor.execute("DELETE FROM sqlite_sequence WHERE name='evaluation_student'")
            cursor.execute("DELETE FROM sqlite_sequence WHERE name='evaluation_teacher'")
            cursor.execute("DELETE FROM sqlite_sequence WHERE name='evaluation_career'")

        self.stdout.write('Creando carreras...')

        informatica = Career.objects.create(name='Ingeniería en Informática')
        administracion = Career.objects.create(name='Administración de Empresas')
        industrial = Career.objects.create(name='Ingeniería Industrial')

        self.stdout.write('Creando docentes...')

        ana = Teacher.objects.create(name='Ana Pérez')
        carlos = Teacher.objects.create(name='Carlos Soto')
        maria = Teacher.objects.create(name='María Rivas')
        jorge = Teacher.objects.create(name='Jorge Muñoz')

        self.stdout.write('Creando estudiantes...')

        estudiante_demo = Student.objects.create(
            name='Estudiante Demo',
            career=informatica
        )

        estudiante_admin = Student.objects.create(
            name='Camila Torres',
            career=administracion
        )

        estudiante_industrial = Student.objects.create(
            name='Diego Ramírez',
            career=industrial
        )

        self.stdout.write('Creando cursos...')

        web = Course.objects.create(
            code='WEB101',
            name='Aplicaciones y Tecnologías Web',
            teacher=ana,
            career=informatica,
            semester=1,
            year=2026
        )

        bd = Course.objects.create(
            code='BD201',
            name='Bases de Datos',
            teacher=carlos,
            career=informatica,
            semester=1,
            year=2026
        )

        programacion = Course.objects.create(
            code='PROG301',
            name='Programación Backend',
            teacher=maria,
            career=informatica,
            semester=2,
            year=2026
        )

        gestion = Course.objects.create(
            code='ADM110',
            name='Gestión Organizacional',
            teacher=jorge,
            career=administracion,
            semester=1,
            year=2026
        )

        marketing = Course.objects.create(
            code='MKT220',
            name='Marketing Digital',
            teacher=ana,
            career=administracion,
            semester=2,
            year=2025
        )

        procesos = Course.objects.create(
            code='IND150',
            name='Gestión de Procesos',
            teacher=carlos,
            career=industrial,
            semester=1,
            year=2026
        )

        calidad = Course.objects.create(
            code='IND260',
            name='Control de Calidad',
            teacher=maria,
            career=industrial,
            semester=2,
            year=2025
        )

        self.stdout.write('Creando inscripciones...')

        enrollment_web = Enrollment.objects.create(
            student=estudiante_demo,
            course=web
        )

        enrollment_bd = Enrollment.objects.create(
            student=estudiante_demo,
            course=bd
        )

        enrollment_programacion = Enrollment.objects.create(
            student=estudiante_demo,
            course=programacion
        )

        enrollment_gestion = Enrollment.objects.create(
            student=estudiante_admin,
            course=gestion
        )

        enrollment_marketing = Enrollment.objects.create(
            student=estudiante_admin,
            course=marketing
        )

        enrollment_procesos = Enrollment.objects.create(
            student=estudiante_industrial,
            course=procesos
        )

        enrollment_calidad = Enrollment.objects.create(
            student=estudiante_industrial,
            course=calidad
        )

        self.stdout.write('Creando evaluaciones de ejemplo...')

        Evaluation.objects.create(
            enrollment=enrollment_web,
            grade=6,
            comment='Curso claro, con buenos ejemplos prácticos.'
        )

        Evaluation.objects.create(
            enrollment=enrollment_bd,
            grade=5,
            comment='Buen contenido, aunque algunas clases podrían ser más dinámicas.'
        )

        Evaluation.objects.create(
            enrollment=enrollment_gestion,
            grade=6,
            comment='La docente explica bien y relaciona los contenidos con casos reales.'
        )

        Evaluation.objects.create(
            enrollment=enrollment_marketing,
            grade=7,
            comment='Excelente curso, muy aplicado y fácil de seguir.'
        )

        Evaluation.objects.create(
            enrollment=enrollment_procesos,
            grade=4,
            comment='El curso es útil, pero faltó mayor claridad en algunos temas.'
        )

        self.stdout.write(self.style.SUCCESS('Datos iniciales cargados correctamente.'))