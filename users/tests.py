from django.test import TestCase
from django.urls import reverse


class AuthenticationViewsTests(TestCase):
    def test_signup_creates_and_logs_in_user(self):
        response = self.client.post(reverse("signup"), {
            "username": "ada",
            "email": "ada@example.com",
            "password1": "StrongPassword123!",
            "password2": "StrongPassword123!",
        })
        self.assertRedirects(response, reverse("dashboard"))
        self.assertTrue(response.wsgi_request.user.is_authenticated)

    def test_dashboard_requires_authentication(self):
        response = self.client.get(reverse("dashboard"))
        self.assertRedirects(response, f"{reverse('login')}?next={reverse('dashboard')}")

    def test_forgot_password_page_loads(self):
        response = self.client.get(reverse("password_reset"))
        self.assertContains(response, "Forgot your password?")
