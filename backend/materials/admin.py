from django.contrib import admin
from .models import Material


@admin.register(Material)
class MaterialAdmin(admin.ModelAdmin):
    list_display = ('title', 'subject', 'group', 'teacher', 'uploaded_at')
    list_filter = ('subject', 'group')
    search_fields = ('title', 'description')
from django.contrib import admin
from .models import Material


@admin.register(Material)
class MaterialAdmin(admin.ModelAdmin):

    list_display = (
        'title',
        'subject',
        'group',
        'teacher',
        'uploaded_at',
    )

    list_filter = (
        'subject',
        'group',
    )

    search_fields = ('title',)
