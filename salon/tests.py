from django.core import mail
from django.test import TestCase
from django.urls import reverse


class ContactViewTests(TestCase):
    def test_contact_form_renders_subject_field(self):
        response = self.client.get(reverse("salon:contact"))
        self.assertEqual(response.status_code, 200)
        self.assertIn('name="subject"', response.content.decode())

    def test_valid_contact_form_sends_email_and_redirects(self):
        data = {
            "name": "Test User",
            "email": "test@example.com",
            "subject": "Booking question",
            "message": "Hello there",
        }
        response = self.client.post(reverse("salon:contact"), data)
        self.assertEqual(response.status_code, 302)
        self.assertEqual(response["Location"], reverse("salon:contact"))

        self.assertEqual(len(mail.outbox), 1)
        email = mail.outbox[0]
        self.assertIn("Booking question", email.subject)
        self.assertIn("Subject: Booking question", email.body)
        self.assertIn("test@example.com", email.reply_to or [])
        self.assertEqual(email.extra_headers.get("Reply-To"), "test@example.com")

    def test_invalid_contact_form_shows_errors(self):
        data = {
            "name": "Test User",
            "email": "",  # missing email
            "subject": "No email",
            "message": "Hello",
        }
        response = self.client.post(reverse("salon:contact"), data)
        self.assertEqual(response.status_code, 200)
        self.assertIn("Please correct the errors below.", response.content.decode())
        self.assertEqual(len(mail.outbox), 0)

