from django.core.exceptions import ValidationError
from django.contrib.auth import get_user_model
from django.test import TestCase
from rest_framework import status
from .models import Contact, Profile, Project, Skill


class PortfolioAPITests(TestCase):
    def test_home_page_hides_swagger_and_admin_for_visitors(self):
        response = self.client.get('/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertTemplateUsed(response, 'index.html')
        self.assertNotContains(response, '/api/docs/')
        self.assertNotContains(response, '/admin/')
        self.assertEqual(response['X-Content-Type-Options'], 'nosniff')
        self.assertEqual(response['X-Frame-Options'], 'DENY')

    def test_empty_profile_endpoint(self):
        response = self.client.get('/api/profile/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['contacts'], [])
        self.assertEqual(response.data['focus_area'], 'Backend')

    def test_read_only_endpoints_with_data(self):
        Profile.objects.create(
            name='Islom Keldibekov',
            title='Python Backend Developer',
            bio='Innovatsiyalar bilan kelajakni quramiz.',
            focus_area='Backend',
            main_language='Python',
            experience_years='3+',
        )
        Contact.objects.create(label='Telegram', url='https://t.me/islom', order=1)
        Skill.objects.create(name='Django', category='Backend Development', percent=95, order=1)
        Project.objects.create(
            title='DevPortfolio',
            description='Shaxsiy portfolio platformasi.',
            tech_stack='Django, DRF, PostgreSQL',
            url='https://github.com/islom/portfolio',
            order=1,
        )

        profile_res = self.client.get('/api/profile/')
        self.assertEqual(profile_res.status_code, status.HTTP_200_OK)
        self.assertEqual(profile_res.data['name'], 'Islom Keldibekov')
        self.assertEqual(profile_res.data['experience_years'], '3+')
        self.assertEqual(len(profile_res.data['contacts']), 1)

        skills_res = self.client.get('/api/skills/')
        self.assertEqual(skills_res.status_code, status.HTTP_200_OK)
        self.assertEqual(skills_res.data[0]['name'], 'Django')
        self.assertEqual(skills_res.data[0]['percent'], 95)

        projects_res = self.client.get('/api/projects/')
        self.assertEqual(projects_res.status_code, status.HTTP_200_OK)
        self.assertEqual(projects_res.data[0]['title'], 'DevPortfolio')

    def test_endpoints_are_read_only(self):
        self.assertEqual(self.client.post('/api/profile/', {}).status_code, status.HTTP_405_METHOD_NOT_ALLOWED)
        self.assertEqual(self.client.post('/api/skills/', {}).status_code, status.HTTP_405_METHOD_NOT_ALLOWED)
        self.assertEqual(self.client.post('/api/projects/', {}).status_code, status.HTTP_405_METHOD_NOT_ALLOWED)

    def test_swagger_docs_only_for_admin(self):
        anon_res = self.client.get('/api/docs/')
        self.assertEqual(anon_res.status_code, status.HTTP_403_FORBIDDEN)

        User = get_user_model()
        admin_user = User.objects.create_superuser('admin', 'admin@example.com', 'pass12345')
        self.client.force_login(admin_user)

        home_res = self.client.get('/')
        self.assertNotContains(home_res, '/api/docs/')
        self.assertNotContains(home_res, '/admin/')

        docs_res = self.client.get('/api/docs/')
        self.assertEqual(docs_res.status_code, status.HTTP_200_OK)

    def test_contact_url_blocks_unsafe_schemes(self):
        bad_contact = Contact(label='XSS', url='javascript:alert(1)')
        with self.assertRaises(ValidationError):
            bad_contact.full_clean()
