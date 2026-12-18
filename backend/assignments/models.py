
from django.db import models
from django.utils import timezone
from academics.models import Group, Subject
from teachers.models import Teacher
from students.models import Student


class Assignment(models.Model):

    title = models.CharField(max_length=200)

    description = models.TextField()

    group = models.ForeignKey(
        Group,
        on_delete=models.CASCADE,
        related_name='assignments'
    )

    subject = models.ForeignKey(
        Subject,
        on_delete=models.CASCADE,
        related_name='assignments'
    )

    teacher = models.ForeignKey(
        Teacher,
        on_delete=models.CASCADE,
        related_name='assignments'
    )

    deadline = models.DateTimeField()

    created_at = models.DateTimeField(
        default=timezone.now
    )

    def __str__(self):
        return self.title


class Submission(models.Model):

    STATUS_CHOICES = [
        ('submitted', 'Отправлено'),
        ('checked', 'Проверено'),
        ('late', 'С опозданием'),
    ]

    assignment = models.ForeignKey(
        Assignment,
        on_delete=models.CASCADE,
        related_name='submissions'
    )

    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE,
        related_name='submissions'
    )

    answer = models.TextField(blank=True)

    file = models.FileField(
        upload_to='submissions/',
        blank=True,
        null=True
    )

    submitted_at = models.DateTimeField(
        auto_now_add=True
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='submitted'
    )

    def __str__(self):
        return f'{self.student} - {self.assignment}'
