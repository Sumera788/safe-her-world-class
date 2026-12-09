from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
import uuid

class UserProfile(models.Model):
 user=models.OneToOneField(User,on_delete=models.CASCADE,related_name="profile")
 phone=models.CharField(max_length=30,blank=True)
 city=models.CharField(max_length=100,blank=True)
 emergency_message=models.CharField(max_length=250,default="I may need help. Please contact me.")
 location_sharing_enabled=models.BooleanField(default=False)
 created_at=models.DateTimeField(auto_now_add=True)
 def __str__(self): return f"Profile: {self.user.username}"

class TrustedContact(models.Model):
 user=models.ForeignKey(User,on_delete=models.CASCADE,related_name="trusted_contacts")
 name=models.CharField(max_length=100)
 phone=models.CharField(max_length=30)
 email=models.EmailField(blank=True)
 relationship=models.CharField(max_length=50,blank=True)
 priority=models.PositiveSmallIntegerField(default=1)
 verified=models.BooleanField(default=False)
 notify_email=models.BooleanField(default=True)
 created_at=models.DateTimeField(auto_now_add=True)
 class Meta: ordering=["priority","name"]
 def __str__(self): return f"{self.name} ({self.user.username})"

class EmergencyAlert(models.Model):
 STATUS=[("saved","Saved"),("email_sent","Email sent"),("failed","Notification failed"),("cancelled","Cancelled")]
 user=models.ForeignKey(User,on_delete=models.CASCADE,related_name="alerts")
 message=models.CharField(max_length=250)
 latitude=models.DecimalField(max_digits=10,decimal_places=7,null=True,blank=True)
 longitude=models.DecimalField(max_digits=10,decimal_places=7,null=True,blank=True)
 location_timestamp=models.DateTimeField(null=True,blank=True)
 status=models.CharField(max_length=20,choices=STATUS,default="saved")
 provider_detail=models.CharField(max_length=250,blank=True)
 created_at=models.DateTimeField(auto_now_add=True)
 def __str__(self): return f"SOS {self.user.username} #{self.pk}"

class LocationShare(models.Model):
 user=models.ForeignKey(User,on_delete=models.CASCADE,related_name="location_shares")
 token=models.UUIDField(default=uuid.uuid4,unique=True,editable=False)
 latitude=models.DecimalField(max_digits=10,decimal_places=7)
 longitude=models.DecimalField(max_digits=10,decimal_places=7)
 expires_at=models.DateTimeField()
 active=models.BooleanField(default=True)
 created_at=models.DateTimeField(auto_now_add=True)
 def is_valid(self): return self.active and self.expires_at>timezone.now()

class IncidentReport(models.Model):
 CATEGORIES=[("harassment","Harassment"),("unsafe_place","Unsafe place"),("transport","Transport concern"),("other","Other")]
 STATUS=[("submitted","Submitted"),("reviewed","Reviewed"),("closed","Closed")]
 user=models.ForeignKey(User,on_delete=models.CASCADE,related_name="incident_reports")
 category=models.CharField(max_length=30,choices=CATEGORIES)
 description=models.TextField()
 location_text=models.CharField(max_length=200,blank=True)
 incident_date=models.DateTimeField(null=True,blank=True)
 status=models.CharField(max_length=20,choices=STATUS,default="submitted")
 created_at=models.DateTimeField(auto_now_add=True)
 def __str__(self): return f"{self.get_category_display()} — {self.user.username}"

class Evidence(models.Model):
 report=models.ForeignKey(IncidentReport,on_delete=models.CASCADE,related_name="evidence")
 file=models.FileField(upload_to="incident_evidence/")
 original_name=models.CharField(max_length=255)
 uploaded_at=models.DateTimeField(auto_now_add=True)

class Notification(models.Model):
 user=models.ForeignKey(User,on_delete=models.CASCADE,related_name="notifications")
 title=models.CharField(max_length=150)
 body=models.CharField(max_length=300)
 read=models.BooleanField(default=False)
 delivery_type=models.CharField(max_length=30,default="in_app")
 delivered=models.BooleanField(default=True)
 created_at=models.DateTimeField(auto_now_add=True)
 def __str__(self): return self.title

class SafetyResource(models.Model):
 title=models.CharField(max_length=150)
 category=models.CharField(max_length=80)
 description=models.TextField()
 link=models.URLField(blank=True)
 active=models.BooleanField(default=True)
 def __str__(self): return self.title

class ChatMessage(models.Model):
 user=models.ForeignKey(User,on_delete=models.CASCADE,related_name="chat_messages")
 question=models.TextField()
 answer=models.TextField()
 created_at=models.DateTimeField(auto_now_add=True)
