
from django.db import models
from teachers.models import Teacher
from academics.models import Group


class Announcement(models.Model):

    title = models.CharField(max_length=200)

    content = models.TextField()

    author = models.ForeignKey(
        Teacher,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='announcements'
    )

    group = models.ForeignKey(
        Group,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name='announcements'
    )

    is_important = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

    class Meta:
        ordering = ['-created_at']
