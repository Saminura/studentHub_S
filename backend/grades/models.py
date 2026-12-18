
from django.db import models
from students.models import Student
from teachers.models import Teacher
from academics.models import Subject
from assignments.models import Assignment


class Grade(models.Model):

    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE,
        related_name='grades'
    )

    teacher = models.ForeignKey(
        Teacher,
        on_delete=models.SET_NULL,
        null=True,
        related_name='grades'
    )

    subject = models.ForeignKey(
        Subject,
        on_delete=models.CASCADE,
        related_name='grades'
    )

    assignment = models.ForeignKey(
        Assignment,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='grades'
    )

    score = models.PositiveSmallIntegerField()

    max_score = models.PositiveSmallIntegerField(default=100)

    comment = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.student} - {self.score}/{self.max_score}'

    class Meta:
        ordering = ['-created_at']
