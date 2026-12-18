
from django.db import models
from students.models import Student


class Notification(models.Model):

    TYPE_CHOICES = [
        ('assignment', 'Новое задание'),
        ('schedule', 'Изменение расписания'),
        ('grade', 'Новая оценка'),
        ('material', 'Новый материал'),
        ('announcement', 'Объявление'),
        ('other', 'Другое'),
    ]

    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE,
        related_name='notifications'
    )

    title = models.CharField(max_length=200)

    message = models.TextField()

    notification_type = models.CharField(
        max_length=20,
        choices=TYPE_CHOICES,
        default='other'
    )

    is_read = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

    class Meta:
        ordering = ['-created_at']
