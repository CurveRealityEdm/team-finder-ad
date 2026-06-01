from django.db import models
from django.conf import settings

SKILL_NAME_MAX_LENGTH = 100
PROJECT_NAME_MAX_LENGTH = 255
PROJECT_STATUS_MAX_LENGTH = 10
STATUS_OPEN = 'open'
STATUS_CLOSED = 'closed'

PROJECT_STATUS_CHOICES = [
    (STATUS_OPEN, 'Открыт'),
    (STATUS_CLOSED, 'Закрыт'),
]


class Skill(models.Model):
    name = models.CharField(max_length=SKILL_NAME_MAX_LENGTH, unique=True, verbose_name='Навык')

    class Meta:
        ordering = ['name']
        verbose_name = 'Навык'
        verbose_name_plural = 'Навыки'

    def __str__(self):
        return self.name


class Project(models.Model):
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='owned_projects',
        verbose_name='Автор',
    )
    name = models.CharField(max_length=PROJECT_NAME_MAX_LENGTH, verbose_name='Название')
    description = models.TextField(blank=True, verbose_name='Описание')
    github_url = models.URLField(blank=True, verbose_name='Ссылка на GitHub')
    status = models.CharField(
        max_length=PROJECT_STATUS_MAX_LENGTH,
        choices=PROJECT_STATUS_CHOICES,
        default=STATUS_OPEN,
        verbose_name='Статус',
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата публикации')
    participants = models.ManyToManyField(
        settings.AUTH_USER_MODEL,
        related_name='participating_projects',
        blank=True,
        verbose_name='Участники',
    )
    skills = models.ManyToManyField(
        Skill,
        related_name='projects',
        blank=True,
        verbose_name='Необходимые навыки',
    )

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Проект'
        verbose_name_plural = 'Проекты'

    def __str__(self):
        return self.name
