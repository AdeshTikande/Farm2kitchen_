from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import Farmer, Hotel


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


class LoginFlowTests(TestCase):
    def setUp(self):
        self.farmer_user = User.objects.create_user(
            username="farmer@example.test",
            password="test-password-123",
        )
        Farmer.objects.create(
            user=self.farmer_user,
            full_name="Test Farmer",
            farm_name="Test Farm",
            phone="5550100",
            email="farmer@example.test",
        )
        self.hotel_user = User.objects.create_user(
            username="hotel@example.test",
            password="test-password-123",
        )
        Hotel.objects.create(
            user=self.hotel_user,
            full_name="Test Hotel",
            hotel_name="Test Hotel",
            phone="5550101",
            email="hotel@example.test",
        )

    def test_role_login_pages_render_existing_login_form(self):
        for route in ("login_farmer", "login_hotel"):
            with self.subTest(route=route):
                response = self.client.get(reverse(route))
                self.assertEqual(response.status_code, 200)
                self.assertContains(
                    response,
                    f'action="{reverse("smart_login")}"',
                )

    def test_farmer_login_redirects_to_farmer_dashboard(self):
        response = self.client.post(
            reverse("smart_login"),
            {"username": "farmer@example.test", "password": "test-password-123"},
        )

        self.assertRedirects(response, reverse("farmer_dashboard"))

    def test_hotel_login_redirects_to_hotel_dashboard(self):
        response = self.client.post(
            reverse("smart_login"),
            {"username": "hotel@example.test", "password": "test-password-123"},
        )

        self.assertRedirects(response, reverse("hotel_dashboard"))

    def test_invalid_login_shows_error_instead_of_silent_home_redirect(self):
        response = self.client.post(
            reverse("smart_login"),
            {"username": "farmer@example.test", "password": "wrong-password"},
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Invalid email or password.")
