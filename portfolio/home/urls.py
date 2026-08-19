
from home import views
from django.urls import path

urlpatterns = [
      # root path should not begin with a slash
      path("", views.home, name="home"),
      path("home/", views.home, name="home"),
      path("project/", views.project, name="project"),
      path("service/", views.service, name="service"),
      path("skills/", views.skills, name="skills"),
      path("education/", views.education, name="education"),
      path("about/", views.about, name="about"),
      path("contact/", views.contact, name="contact"),
]