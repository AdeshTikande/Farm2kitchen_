from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import Farmer


class PublicRegistrationTests(TestCase):
    def test_registration_hashes_password_without_storing_it_on_profile(self):
        response = self.client.post(
            reverse("register_api"),
            {
                "email": "farmer@example.test",
                "password": "test-password-123",
                "role": "Farmer",
                "full_name": "Test Farmer",
                "entity_name": "Test Farm",
                "phone": "5550100",
            },
        )

        self.assertEqual(response.status_code, 200)
        user = User.objects.get(username="farmer@example.test")
        farmer = Farmer.objects.get(user=user)
        self.assertTrue(user.check_password("test-password-123"))
        self.assertFalse(hasattr(farmer, "password"))


class AdminAccessTests(TestCase):
    def test_farmer_management_requires_superuser(self):
        response = self.client.get(reverse("manage_farmers"))

        self.assertEqual(response.status_code, 302)
        self.assertIn("/admin/login/", response["Location"])
