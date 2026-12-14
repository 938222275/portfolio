from django.contrib import admin
from .models import Contact, Profile, Project, Skill


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('name', 'title', 'focus_area', 'main_language', 'experience_years')


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'percent', 'order')
    list_editable = ('category', 'percent', 'order')


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('title', 'tech_stack', 'url', 'order')
    list_editable = ('order',)


@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ('label', 'url', 'order')
    list_editable = ('order',)
