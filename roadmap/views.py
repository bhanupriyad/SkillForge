from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required

from .roadmap_engine import RoadmapEngine
from .skill_data import SKILLS
from .models import Skill


def home(request):

    if request.method == "POST":

        career_goal = request.POST.get("career_goal")
        skills = request.POST.get("skills")
        hours = request.POST.get("hours")
        duration = request.POST.get("duration")

        engine = RoadmapEngine(career_goal, skills)

        request.session["career_goal"] = career_goal
        request.session["skills"] = skills
        request.session["hours"] = hours
        request.session["duration"] = duration

        context = {

            "career_goal": career_goal,
            "hours": hours,
            "duration": duration,

            "known_skills": engine.get_known_skills(),
            "missing_skills": engine.get_missing_skills(),
            "score": engine.readiness_score(),

        }

        return render(request, "analysis.html", context)

    return render(request, "home.html")


@login_required
def dashboard(request):

    career_goal = request.session.get("career_goal")
    skills = request.session.get("skills")
    hours = request.session.get("hours")
    duration = request.session.get("duration")

    if not career_goal:
        return redirect("home")

    engine = RoadmapEngine(career_goal, skills)

    total_skills = Skill.objects.count()

    context = {

        "career_goal": career_goal,
        "hours": hours,
        "duration": duration,

        "progress": 0,
        "completed": 0,
        "total_skills": total_skills,

        "score": engine.readiness_score(),

    }

    return render(
        request,
        "dashboard.html",
        context
    )


def learning(request):

    career_goal = request.session.get("career_goal")
    skills = request.session.get("skills")

    if not career_goal:
        return redirect("home")

    engine = RoadmapEngine(career_goal, skills)

    context = {

        "career_goal": career_goal,
        "phases": engine.get_phases()

    }

    return render(
        request,
        "learning.html",
        context
    )


def skill_detail(request, skill_name):

    skill = SKILLS.get(skill_name)

    if not skill:
        return render(request, "404.html")

    context = {

        "skill_name": skill_name,
        "skill": skill,

    }

    return render(
        request,
        "skill_detail.html",
        context
    )