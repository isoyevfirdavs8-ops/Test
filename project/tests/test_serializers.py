from django.contrib.auth import get_user_model
from rest_framework.test import APITestCase
from rest_framework import status

from project.models import Project

User = get_user_model()

class ProjectAPITestCase(APITestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username="ali",
            password="StrongPass123"
        )

        self.list_url = "/api/projects/"

    def test_unauthenticated_user_cannot_list_projects(self):
        response = self.client.get(self.list_url)

        self.assertEqual(
            response.status_code,
            status.HTTP_401_UNAUTHORIZED
        )

    def test_authenticated_user_can_list_projects(self):
        self.client.force_authenticate(user=self.user)

        response = self.client.get(self.list_url)

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )

    def test_authenticated_user_can_create_project(self):
        self.client.force_authenticate(user=self.user)

        payload = {
            "title": "Ustudy LMS",
            "description": "O‘quv markaz boshqaruv tizimi",
            "is_active": True
        }

        response = self.client.post(
            self.list_url,
            payload,
            format="json"
        )

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data["title"], "Ustudy LMS")
        self.assertEqual(response.data["owner"], self.user.username)
        self.assertEqual(Project.objects.count(), 1)
        self.assertEqual(Project.objects.first().owner, self.user)
