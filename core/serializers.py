from rest_framework import serializers
from .models import Contact, ContactMessage, Profile, Project, Skill


class ContactSerializer(serializers.ModelSerializer):
    class Meta:
        model = Contact
        fields = ('id', 'label', 'url')


class ProfileSerializer(serializers.ModelSerializer):
    contacts = serializers.SerializerMethodField()

    class Meta:
        model = Profile
        fields = (
            'id',
            'name',
            'title',
            'bio',
            'avatar_url',
            'focus_area',
            'main_language',
            'current_activity',
            'experience_years',
            'location',
            'contacts',
        )

    def get_contacts(self, obj):
        return ContactSerializer(Contact.objects.all(), many=True).data


class SkillSerializer(serializers.ModelSerializer):
    class Meta:
        model = Skill
        fields = ('id', 'name', 'category', 'percent')


class ProjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Project
        fields = ('id', 'title', 'description', 'tech_stack', 'url', 'image_url')


class ContactMessageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContactMessage
        fields = ('name', 'contact', 'message')
