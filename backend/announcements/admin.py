from django.contrib import admin
from .models import Announcement


@admin.register(Announcement)
class AnnouncementAdmin(admin.ModelAdmin):

    list_display = (
        'title',
        'author',
        'group',
        'is_important',
        'created_at',
    )

    list_filter = (
        'is_important',
        'group',
    )

    search_fields = ('title', 'content')