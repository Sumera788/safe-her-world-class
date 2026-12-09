from django.test import TestCase,Client
from django.contrib.auth.models import User
from .models import TrustedContact,EmergencyAlert,IncidentReport
class SafeHerTests(TestCase):
 def setUp(self):
  self.user=User.objects.create_user(username="testuser",password="TestPass123!")
  self.client=Client()
 def test_home_loads(self): self.assertEqual(self.client.get("/").status_code,200)
 def test_signup_page_loads(self): self.assertEqual(self.client.get("/signup/").status_code,200)
 def test_dashboard_requires_login(self): self.assertEqual(self.client.get("/dashboard/").status_code,302)
 def test_contact_is_user_owned(self):
  other=User.objects.create_user(username="other",password="TestPass123!")
  c=TrustedContact.objects.create(user=other,name="Private",phone="123")
  self.client.login(username="testuser",password="TestPass123!")
  self.assertEqual(self.client.post(f"/contacts/{c.pk}/delete/").status_code,302)
  self.assertTrue(TrustedContact.objects.filter(pk=c.pk).exists())
 def test_sos_saves_alert(self):
  self.client.login(username="testuser",password="TestPass123!")
  response=self.client.post("/sos/",{"message":"Need assistance","latitude":"","longitude":""})
  self.assertEqual(response.status_code,302)
  self.assertEqual(EmergencyAlert.objects.filter(user=self.user).count(),1)
