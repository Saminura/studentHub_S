
from django.db import models
from academics.models import Group, Subject
from teachers.models import Teacher


class Schedule(models.Model):

    DAYS = [
        ('monday', 'Понедельник'),
        ('tuesday', 'Вторник'),
        ('wednesday', 'Среда'),
        ('thursday', 'Четверг'),
        ('friday', 'Пятница'),
        ('saturday', 'Суббота'),
    ]

    group = models.ForeignKey(
        Group,
        on_delete=models.CASCADE,
        related_name='schedule'
    )

    subject = models.ForeignKey(
        Subject,
        on_delete=models.CASCADE,
        related_name='schedule'
    )

    teacher = models.ForeignKey(
        Teacher,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='schedule'
    )

    day = models.CharField(
        max_length=20,
        choices=DAYS
    )

    start_time = models.TimeField()
    end_time = models.TimeField()

    classroom = models.CharField(max_length=50)

    def __str__(self):
        return f'{self.subject} - {self.group} - {self.day}'

    class Meta:
        ordering = ['day', 'start_time']
