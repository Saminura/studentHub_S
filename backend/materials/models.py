
from django.db import models
from academics.models import Group, Subject
from teachers.models import Teacher


class Material(models.Model):

    title = models.CharField(max_length=200)

    description = models.TextField(blank=True)

    subject = models.ForeignKey(
        Subject,
        on_delete=models.CASCADE,
        related_name='materials'
    )

    group = models.ForeignKey(
        Group,
        on_delete=models.CASCADE,
        related_name='materials'
    )

    teacher = models.ForeignKey(
        Teacher,
        on_delete=models.CASCADE,
        related_name='materials'
    )

    file = models.FileField(
        upload_to='materials/'
    )

    uploaded_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.title

    class Meta:
        ordering = ['-uploaded_at']
