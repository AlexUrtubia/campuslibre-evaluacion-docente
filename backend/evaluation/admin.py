from django.contrib import admin
from .models import Career, Student, Teacher, Course, Enrollment, Evaluation

admin.site.register(Career)
admin.site.register(Student)
admin.site.register(Teacher)
admin.site.register(Course)
admin.site.register(Enrollment)
admin.site.register(Evaluation)