from django.core.validators import MaxValueValidator, MinValueValidator, RegexValidator
from django.db import models

contact_url_validator = RegexValidator(
    regex=r'^(https?://|mailto:)',
    message='Faqat http://, https:// yoki mailto: bilan boshlanuvchi havola kiriting.',
)


class Profile(models.Model):
    name = models.CharField('Ism', max_length=100)
    title = models.CharField('Kasbiy lavozim', max_length=120, default='Python Backend Developer')
    bio = models.TextField('Men haqimda')
    avatar_url = models.URLField('Profil rasmi havolasi', blank=True)
    focus_area = models.CharField('Asosiy yo‘nalish', max_length=50, default='Backend')
    main_language = models.CharField('Asosiy dasturlash tili', max_length=50, default='Python')
    current_activity = models.CharField('Hozirgi faoliyat', max_length=180, default='Python va Django bilan API loyihalar yaratish',)
    experience_years = models.CharField('Ish tajribasi', max_length=20, default='1+')
    location = models.CharField('Joylashuv', max_length=100, blank=True, default="Toshkent, O'zbekiston",)

    class Meta:
        verbose_name = 'Profil'
        verbose_name_plural = 'Profil ma’lumotlari'

    def __str__(self):
        return self.name


class Skill(models.Model):
    name = models.CharField('Ko‘nikma nomi', max_length=60)
    category = models.CharField('Ko‘nikma yo‘nalishi', max_length=50, default='Backend Development')
    percent = models.PositiveSmallIntegerField('O‘zlashtirish darajasi (%)', default=90, validators=[MinValueValidator(0), MaxValueValidator(100)],)
    order = models.PositiveIntegerField('Tartib raqami', default=0)

    class Meta:
        verbose_name = 'Ko‘nikma'
        verbose_name_plural = 'Ko‘nikmalar'
        ordering = ['order', 'id']

    def __str__(self):
        return f'{self.name} ({self.category})'


class Project(models.Model):
    title = models.CharField('Loyiha nomi', max_length=120)
    description = models.CharField('Loyiha tavsifi', max_length=255)
    tech_stack = models.CharField('Ishlatilgan texnologiyalar', max_length=150, blank=True)
    url = models.URLField('Loyiha havolasi')
    image_url = models.URLField('Loyiha rasmi havolasi', blank=True)
    order = models.PositiveIntegerField('Tartib raqami', default=0)

    class Meta:
        verbose_name = 'Loyiha'
        verbose_name_plural = 'Loyihalar'
        ordering = ['order', 'id']

    def __str__(self):
        return self.title


class Contact(models.Model):
    label = models.CharField('Aloqa nomi', max_length=50)
    url = models.CharField(
        'Aloqa havolasi',
        max_length=255,
        validators=[contact_url_validator],
    )
    order = models.PositiveIntegerField('Tartib raqami', default=0)

    class Meta:
        verbose_name = 'Aloqa'
        verbose_name_plural = 'Aloqa ma’lumotlari'
        ordering = ['order', 'id']

    def __str__(self):
        return self.label


class ContactMessage(models.Model):
    name = models.CharField('Ism', max_length=100)
    contact = models.CharField('Email, telefon yoki Telegram', max_length=150)
    message = models.TextField('Xabar', max_length=2000)
    is_read = models.BooleanField('O‘qilgan', default=False)
    created_at = models.DateTimeField('Yuborilgan vaqti', auto_now_add=True)

    class Meta:
        verbose_name = 'Xabar'
        verbose_name_plural = 'Kelgan xabarlar'
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.name} ({self.contact})'
