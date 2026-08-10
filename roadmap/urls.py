from django.urls import path

from . import views

urlpatterns = [

    path(
        "",
        views.home,
        name="home",
    ),

    path(
        "dashboard/",
        views.dashboard,
        name="dashboard",
    ),

    path(
        "learning/",
        views.learning,
        name="learning",
    ),

    path(
        "complete/<int:skill_id>/",
        views.complete_skill,
        name="complete_skill",
    ),

    path(
        "skill/<str:skill_name>/",
        views.skill_detail,
        name="skill_detail",
    ),

]