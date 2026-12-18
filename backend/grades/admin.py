from django.contrib import admin
from .models import Grade


@admin.register(Grade)
class GradeAdmin(admin.ModelAdmin):
    list_display = (
        'student',
        'subject',
        'score',
        'max_score',
        'teacher',
        'created_at'
    )

    list_filter = ('subject', 'teacher', 'created_at')

    search_fields = (
        'student__user__username',
        'student__user__first_name',
        'student__user__last_name',
        'subject__name'
    )
