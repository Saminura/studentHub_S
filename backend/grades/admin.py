from django.contrib import admin
from .models import Grade


@admin.register(Grade)
class GradeAdmin(admin.ModelAdmin):

    list_display = (
        'student',
        'subject',
        'teacher',
        'score',
        'max_score',
        'created_at',
    )

    list_filter = ('subject', 'teacher')

    search_fields = (
        'student__user__username',
        'subject__name',
    )