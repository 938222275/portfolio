import json

from django.conf import settings
from django.http import HttpResponse
from django.shortcuts import render
from django.utils.safestring import mark_safe
from django.utils.text import Truncator
from drf_yasg.utils import swagger_auto_schema
from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Contact, Profile, Project, Skill
from .serializers import (
    ContactMessageSerializer,
    ContactSerializer,
    ProfileSerializer,
    ProjectSerializer,
    SkillSerializer,
)
from .telegram import notify_new_message
from .throttles import ContactRateThrottle


def get_site_url(request):
    # PythonAnywhere HTTPS'ni proksida yakunlaydi, shuning uchun sxema qo'lda tanlanadi.
    scheme = 'http' if settings.DEBUG else 'https'
    return f'{scheme}://{request.get_host()}'


def to_json_ld(data):
    """JSON'ni <script> ichiga xavfsiz joylash uchun HTML belgilarini almashtiradi."""
    text = json.dumps(data, ensure_ascii=False)
    for char in '<>&':
        text = text.replace(char, f'\\u{ord(char):04x}')
    return mark_safe(text)


def index(request):
    profile = Profile.objects.first()
    name = profile.name if profile else ''
    title = profile.title if profile else 'Python Backend Developer'
    bio = profile.bio if profile else ''
    image = profile.avatar_url if profile else ''
    page_url = f'{get_site_url(request)}/'
    description = Truncator(' '.join(bio.split())).chars(160) or (
        'Python va Django bilan ishonchli backend tizimlar yaratuvchi dasturchi portfoliosi.'
    )

    person = {
        '@context': 'https://schema.org',
        '@type': 'Person',
        'name': name or title,
        'jobTitle': title,
        'description': description,
        'url': page_url,
        'sameAs': list(Contact.objects.filter(url__startswith='http').values_list('url', flat=True)),
    }
    if image:
        person['image'] = image

    return render(request, 'index.html', {
        'profile_name': name,
        'profile_title': title,
        'profile_bio': bio,
        'seo_title': f'{name} — {title}' if name else f'{title} — Portfolio',
        'seo_description': description,
        'seo_image': image,
        'page_url': page_url,
        'json_ld': to_json_ld(person),
    })


def robots_txt(request):
    # /api/ yopilmaydi: sahifa ma'lumotlarini qidiruv botlari ham shu yerdan oladi.
    return HttpResponse(
        f'User-agent: *\nAllow: /\n\nSitemap: {get_site_url(request)}/sitemap.xml\n',
        content_type='text/plain; charset=utf-8',
    )


def sitemap_xml(request):
    return HttpResponse(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        f'  <url><loc>{get_site_url(request)}/</loc></url>\n'
        '</urlset>\n',
        content_type='application/xml; charset=utf-8',
    )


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


class ContactMessageAPIView(APIView):
    authentication_classes = []
    throttle_classes = [ContactRateThrottle]

    @swagger_auto_schema(request_body=ContactMessageSerializer, responses={201: 'Xabar qabul qilindi'})
    def post(self, request):
        serializer = ContactMessageSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        # Yashirin maydonni faqat spam-botlar to'ldiradi: ularga ham muvaffaqiyat qaytadi.
        if not request.data.get('hp_field'):
            notify_new_message(serializer.save())
        return Response({'detail': 'Xabar qabul qilindi.'}, status=status.HTTP_201_CREATED)
