from django.conf import settings
from django.contrib import admin
from django.urls import path
from rest_framework import permissions
from drf_yasg.views import get_schema_view
from drf_yasg import openapi
from core.views import (
    ContactMessageAPIView,
    ProfileAPIView,
    ProjectListAPIView,
    SkillListAPIView,
    index,
    robots_txt,
    sitemap_xml,
)

schema_view = get_schema_view(
    openapi.Info(
        title='Portfolio API',
        default_version='v1',
        description='Backend dasturchi portfoliosi uchun API hujjati',
    ),
    public=False,
    permission_classes=[permissions.IsAdminUser],
)

urlpatterns = [
    path(settings.ADMIN_URL, admin.site.urls),
    path('', index, name='home'),
    path('robots.txt', robots_txt, name='robots'),
    path('sitemap.xml', sitemap_xml, name='sitemap'),
    path('api/profile/', ProfileAPIView.as_view(), name='api-profile'),
    path('api/skills/', SkillListAPIView.as_view(), name='api-skills'),
    path('api/projects/', ProjectListAPIView.as_view(), name='api-projects'),
    path('api/contact/', ContactMessageAPIView.as_view(), name='api-contact'),
    path('api/docs/', schema_view.with_ui('swagger', cache_timeout=0), name='api-docs'),
]
