from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .models import Project, Skill


class ProjectPagesTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.user = get_user_model().objects.create_user(
            email='owner@example.com',
            password='testpass123',
            name='Owner',
            surname='User',
        )
        cls.skill = Skill.objects.create(name='Django')
        cls.project = Project.objects.create(
            owner=cls.user,
            name='Demo project',
            description='Demo description',
        )
        cls.project.skills.add(cls.skill)

    def test_project_list_is_available(self):
        response = self.client.get(reverse('projects:project_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Demo project')

    def test_skill_filter_keeps_matching_project(self):
        response = self.client.get(reverse('projects:project_list'), {'skill': 'Django'})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Demo project')

    def test_project_detail_is_available(self):
        response = self.client.get(reverse('projects:project_detail', args=[self.project.pk]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Какие навыки нужны')
