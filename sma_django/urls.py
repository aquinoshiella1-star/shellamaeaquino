
from django.contrib import admin
from django.urls import include, path
from django.views.generic import TemplateView
from django.contrib.auth import views as auth_views
from django.contrib.auth.decorators import login_required

from students import views as student_views


urlpatterns = [
    path("admin/", admin.site.urls),

    # HOME
    path(
        "",
        login_required(
            TemplateView.as_view(
                template_name="students/portal_home.html"
            )
        ),
        name="home",
    ),

    # LOGIN
    path(
        "login/",
        auth_views.LoginView.as_view(
            template_name="registration/login.html",
            redirect_authenticated_user=True,
        ),
        name="login",
    ),

    # REGISTER
    path(
        "register/",
        student_views.register,
        name="register",
    ),

    # LOGOUT
    path(
        "logout/",
        auth_views.LogoutView.as_view(),
        name="logout",
    ),

    # STUDENTS
    path("students/", include("students.urls")),

    # TEACHERS
    path("teachers/", include("teachers.urls")),
]
