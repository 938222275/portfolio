from django.core.validators import MaxValueValidator, MinValueValidator, RegexValidator
from django.db import models


contact_url_validator = RegexValidator(
    regex=r'^(https?://|mailto:)',
    message='Faqat http://, https:// yoki mailto: bilan boshlanuvchi havola kiriting.',
)


class Profile(models.Model):
    name = models.CharField(max_length=100)
    title = models.CharField(max_length=120, default='Python Backend Developer')
    bio = models.TextField()
    avatar_url = models.URLField(blank=True)
    focus_area = models.CharField(max_length=50, default='Backend')
    main_language = models.CharField(max_length=50, default='Python')
    current_activity = models.CharField(
        max_length=180,
        default='Python va Django bilan API loyihalar yaratish',
    )
    experience_years = models.CharField(max_length=20, default='1+')
    location = models.CharField(max_length=100, blank=True, default="Toshkent, O'zbekiston")

    class Meta:
        verbose_name = 'Profil'
        verbose_name_plural = 'Profil'

    def __str__(self):
        return self.name


class Skill(models.Model):
    name = models.CharField(max_length=60)
    category = models.CharField(max_length=50, default='Backend Development')
    percent = models.PositiveSmallIntegerField(
        default=90,
        validators=[MinValueValidator(0), MaxValueValidator(100)],
    )
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order', 'id']

    def __str__(self):
        return f'{self.name} ({self.category})'


class Project(models.Model):
    title = models.CharField(max_length=120)
    description = models.CharField(max_length=255)
    tech_stack = models.CharField(max_length=150, blank=True)
    url = models.URLField()
    image_url = models.URLField(blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order', 'id']

    def __str__(self):
        return self.title


class Contact(models.Model):
    label = models.CharField(max_length=50)
    url = models.CharField(max_length=255, validators=[contact_url_validator])
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order', 'id']

    def __str__(self):
        return self.label
