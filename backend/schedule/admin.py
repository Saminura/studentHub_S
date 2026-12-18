from django.contrib import admin
from .models import Schedule


@admin.register(Schedule)
class ScheduleAdmin(admin.ModelAdmin):

    list_display = (
        'subject',
        'group',
        'teacher',
        'day',
        'start_time',
        'end_time',
        'classroom',
    )

    list_filter = ('day', 'group', 'subject')