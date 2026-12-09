from django.shortcuts import render,redirect,get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
from django.utils import timezone
from datetime import timedelta
from .forms import SignUpForm,ProfileForm,ContactForm,ReportForm,SOSForm
from .models import UserProfile,EmergencyAlert,TrustedContact,IncidentReport,Notification,ChatMessage,SafetyResource,LocationShare

def home(request): return render(request,"home.html")
def signup(request):
 if request.method=="POST":
  form=SignUpForm(request.POST)
  if form.is_valid():
   user=form.save(); login(request,user); messages.success(request,"Welcome to SafeHer! Set up your trusted circle."); return redirect("dashboard")
 else: form=SignUpForm()
 return render(request,"registration/signup.html",{"form":form})
@login_required
def dashboard(request):
 return render(request,"dashboard.html",{"contacts":request.user.trusted_contacts.all()[:4],"alerts":request.user.alerts.all()[:5],"reports":request.user.incident_reports.all()[:4],"unread":request.user.notifications.filter(read=False).count()})
@login_required
def profile(request):
 profile,_=UserProfile.objects.get_or_create(user=request.user)
 if request.method=="POST":
  form=ProfileForm(request.POST,instance=profile)
  if form.is_valid(): form.save(); messages.success(request,"Profile updated."); return redirect("profile")
 else: form=ProfileForm(instance=profile)
 return render(request,"profile.html",{"form":form})
@login_required
def contacts(request):
 if request.method=="POST":
  form=ContactForm(request.POST)
  if form.is_valid():
   c=form.save(commit=False); c.user=request.user; c.save(); messages.success(request,"Trusted contact saved."); return redirect("contacts")
 else: form=ContactForm()
 return render(request,"contacts.html",{"form":form,"contacts":request.user.trusted_contacts.all()})
@login_required
def edit_contact(request,pk):
 c=get_object_or_404(TrustedContact,pk=pk,user=request.user)
 form=ContactForm(request.POST or None,instance=c)
 if request.method=="POST" and form.is_valid(): form.save(); messages.success(request,"Contact updated."); return redirect("contacts")
 return render(request,"contact_edit.html",{"form":form})
@login_required
def delete_contact(request,pk):
 c=get_object_or_404(TrustedContact,pk=pk,user=request.user)
 if request.method=="POST": c.delete(); messages.success(request,"Contact deleted.")
 return redirect("contacts")
@login_required
def sos(request):
 profile,_=UserProfile.objects.get_or_create(user=request.user)
 if request.method=="POST":
  form=SOSForm(request.POST)
  if form.is_valid():
   lat=form.cleaned_data["latitude"]; lon=form.cleaned_data["longitude"]
   alert=EmergencyAlert.objects.create(user=request.user,message=form.cleaned_data["message"],latitude=lat,longitude=lon,location_timestamp=timezone.now() if lat and lon else None)
   sent=0; errors=[]
   for contact in request.user.trusted_contacts.filter(notify_email=True).exclude(email=""):
    try:
     count=send_mail("SafeHer emergency alert",f"{request.user.username} may need help. Message: {alert.message}\nLocation: {lat or 'not shared'}, {lon or 'not shared'}\nPlease contact them directly.",settings.DEFAULT_FROM_EMAIL,[contact.email],fail_silently=False)
     sent+=count
    except Exception as e: errors.append(str(e)[:100])
   if sent:
    alert.status="email_sent"; alert.provider_detail=f"Email provider accepted {sent} message(s)."; alert.save()
    Notification.objects.create(user=request.user,title="SOS notification email submitted",body=f"Provider accepted {sent} email(s). Check with contacts to confirm receipt.")
    messages.success(request,f"SOS saved. Email provider accepted {sent} message(s); this does not guarantee they read it.")
   else:
    alert.status="failed" if errors else "saved"; alert.provider_detail="Email not configured or no email contacts." if not errors else "Email send error: "+errors[0]; alert.save()
    messages.warning(request,"SOS saved to your account, but no notification email was confirmed.")
   return redirect("dashboard")
 else: form=SOSForm(initial={"message":profile.emergency_message})
 return render(request,"sos.html",{"form":form})
@login_required
def reports(request):
 if request.method=="POST":
  form=ReportForm(request.POST)
  if form.is_valid(): r=form.save(commit=False); r.user=request.user; r.save(); Notification.objects.create(user=request.user,title="Incident report saved",body="Your report is in your private account history."); messages.success(request,"Report saved securely."); return redirect("reports")
 else: form=ReportForm()
 return render(request,"reports.html",{"form":form,"reports":request.user.incident_reports.all()})
@login_required
def report_detail(request,pk): return render(request,"report_detail.html",{"report":get_object_or_404(IncidentReport,pk=pk,user=request.user)})
def resources(request):
 resources=SafetyResource.objects.filter(active=True)
 return render(request,"resources.html",{"resources":resources})
@login_required
def assistant(request):
 answer=""; question=""
 if request.method=="POST":
  question=request.POST.get("question","").strip()
  q=question.lower()
  if any(w in q for w in ["danger","unsafe","follow","threat","help","emergency"]): answer="If you are in immediate danger, move toward a populated place if possible, contact local emergency services or someone you trust, and avoid delaying help for this chatbot. SafeHer cannot dispatch responders."
  elif any(w in q for w in ["route","travel","walk","home"]): answer="Tell a trusted person your destination and ETA, keep your phone charged, use public well-lit routes when possible, and check directions with a reputable map. SafeHer does not verify routes as safe."
  elif any(w in q for w in ["harass","harassment","report"]): answer="Prioritize immediate safety. If safe, record details, tell someone you trust, and consider reaching local authorities or a support organization."
  elif any(w in q for w in ["phone","privacy","location"]): answer="Share location only with people you trust and only for as long as needed. Review browser permissions and stop sharing when finished."
  else: answer="I can provide general safety planning ideas. Tell me whether your question is about travel, emergency preparedness, privacy, or reporting. I am not an emergency dispatcher."
  ChatMessage.objects.create(user=request.user,question=question,answer=answer)
 return render(request,"assistant.html",{"answer":answer,"question":question,"history":request.user.chat_messages.all()[:8]})
@login_required
def fake_call(request): return render(request,"fake_call.html")
@login_required
def explore(request): return render(request,"explore.html")
@login_required
def notifications(request):
 items=request.user.notifications.all()
 if request.method=="POST": items.filter(read=False).update(read=True); messages.success(request,"Notifications marked read."); return redirect("notifications")
 return render(request,"notifications.html",{"items":items})
