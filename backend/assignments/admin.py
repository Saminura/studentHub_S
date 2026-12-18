from django.contrib import admin
from .models import Assignment, Submission


@admin.register(Assignment)
class AssignmentAdmin(admin.ModelAdmin):
    list_display = (
        'title',
        'subject',
        'group',
        'teacher',
        'deadline',
    )

    list_filter = ('group', 'subject')


@admin.register(Submission)
class SubmissionAdmin(admin.ModelAdmin):
    list_display = (
        'assignment',
        'student',
        'status',
        'submitted_at',
    )

    list_filter = ('status',)