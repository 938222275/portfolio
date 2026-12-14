from django.shortcuts import render
from drf_yasg.utils import swagger_auto_schema
from rest_framework import generics
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Contact, Profile, Project, Skill
from .serializers import (
    ContactSerializer,
    ProfileSerializer,
    ProjectSerializer,
    SkillSerializer,
)


def index(request):
    return render(request, 'index.html')


class ProfileAPIView(APIView):
    @swagger_auto_schema(responses={200: ProfileSerializer})
    def get(self, request):
        profile = Profile.objects.first()
        if profile is None:
            return Response({
                'id': None,
                'name': '',
                'title': 'Python Backend Developer',
                'bio': '',
                'avatar_url': '',
                'focus_area': 'Backend',
                'main_language': 'Python',
                'current_activity': 'Python va Django bilan API loyihalar yaratish',
                'experience_years': '1+',
                'location': "Toshkent, O'zbekiston",
                'contacts': ContactSerializer(Contact.objects.all(), many=True).data,
            })
        return Response(ProfileSerializer(profile).data)


class SkillListAPIView(generics.ListAPIView):
    queryset = Skill.objects.all()
    serializer_class = SkillSerializer


class ProjectListAPIView(generics.ListAPIView):
    queryset = Project.objects.all()
    serializer_class = ProjectSerializer
