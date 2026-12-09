from django.contrib import admin
from django.urls import path
from django.contrib.auth import views as auth_views
from safety import views
urlpatterns = [
 path("admin/",admin.site.urls), path("",views.home,name="home"),
 path("signup/",views.signup,name="signup"),
 path("login/",auth_views.LoginView.as_view(template_name="registration/login.html"),name="login"),
 path("logout/",auth_views.LogoutView.as_view(),name="logout"),
 path("password-reset/",auth_views.PasswordResetView.as_view(template_name="registration/password_reset.html",email_template_name="registration/password_reset_email.html",success_url="/password-reset/done/"),name="password_reset"),
 path("password-reset/done/",auth_views.PasswordResetDoneView.as_view(template_name="registration/password_reset_done.html"),name="password_reset_done"),
 path("reset/<uidb64>/<token>/",auth_views.PasswordResetConfirmView.as_view(template_name="registration/password_reset_confirm.html",success_url="/reset/done/"),name="password_reset_confirm"),
 path("reset/done/",auth_views.PasswordResetCompleteView.as_view(template_name="registration/password_reset_complete.html"),name="password_reset_complete"),
 path("dashboard/",views.dashboard,name="dashboard"), path("profile/",views.profile,name="profile"),
 path("contacts/",views.contacts,name="contacts"), path("contacts/<int:pk>/edit/",views.edit_contact,name="edit_contact"), path("contacts/<int:pk>/delete/",views.delete_contact,name="delete_contact"),
 path("sos/",views.sos,name="sos"), path("reports/",views.reports,name="reports"), path("reports/<int:pk>/",views.report_detail,name="report_detail"),
 path("resources/",views.resources,name="resources"), path("assistant/",views.assistant,name="assistant"),
 path("fake-call/",views.fake_call,name="fake_call"), path("explore/",views.explore,name="explore"),
 path("notifications/",views.notifications,name="notifications"),
]
