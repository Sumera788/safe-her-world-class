from django.contrib import admin
from .models import UserProfile,TrustedContact,EmergencyAlert,LocationShare,IncidentReport,Evidence,Notification,SafetyResource,ChatMessage
@admin.register(EmergencyAlert)
class EmergencyAlertAdmin(admin.ModelAdmin):
 list_display=("id","user","status","created_at"); list_filter=("status","created_at"); search_fields=("user__username","message")
@admin.register(IncidentReport)
class IncidentReportAdmin(admin.ModelAdmin):
 list_display=("id","user","category","status","created_at"); list_filter=("category","status"); search_fields=("user__username","description")
for model in [UserProfile,TrustedContact,LocationShare,Evidence,Notification,SafetyResource,ChatMessage]:
 admin.site.register(model)
