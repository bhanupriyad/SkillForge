from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required

from .roadmap_engine import RoadmapEngine
from .skill_data import SKILLS
from .models import Skill, Career, LearningPhase, Progress
from .opportunity_engine import OpportunityEngine
from .models import UserProfile


def home(request):

    if request.method == "POST":

        profile = UserProfile.objects.create(

            user=request.user,

            full_name=request.POST["full_name"],

            branch=request.POST["branch"],

            year=request.POST["year"],

            current_skills=request.POST["skills"],

            interests=", ".join(request.POST.getlist("interests")),

            study_hours=request.POST["study_hours"],

            goal=request.POST["goal"]

        )

        engine = OpportunityEngine(profile)
        request.session["career_goal"] = engine.recommended_paths()[0]

        request.session["skills"] = profile.current_skills

        request.session["hours"] = profile.study_hours

        request.session["duration"] = "8 Weeks"
        

        context = {

            "profile": profile,

            "readiness": engine.get_readiness(),

            "roles": engine.eligible_roles(),

            "paths": engine.recommended_paths(),

            "missing": engine.missing_skills()

        }

        return render(request, "snapshot.html", context)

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

    total_skills = Skill.objects.filter(
        career=engine.career
    ).count()

    completed = Progress.objects.filter(
        user=request.user,
        completed=True
    ).count()

    progress = 0

    if total_skills:
        progress = round((completed / total_skills) * 100)

    context = {

        "career_goal": career_goal,
        "hours": hours,
        "duration": duration,

        "score": engine.readiness_score(),

        "completed": completed,
        "total_skills": total_skills,
        "progress": progress,
        "remaining": total_skills - completed,

    }

    return render(
        request,
        "dashboard.html",
        context
    )
@login_required
def learning(request):

    career_goal = request.session.get("career_goal")
    skills = request.session.get("skills")

    if not career_goal:
        return redirect("home")

    engine = RoadmapEngine(career_goal, skills)

    completed_ids = Progress.objects.filter(
        user=request.user,
        completed=True
    ).values_list("skill_id", flat=True)

    context = {

        "career": engine.career,
        "phases": engine.get_phases(),
        "completed_ids": completed_ids,

    }

    return render(
        request,
        "learning.html",
        context
    )

def skill_detail(request, skill_name):

    skill = Skill.objects.filter(name=skill_name).first()

    if not skill:
        return render(request, "404.html")

    info = SKILLS.get(skill_name)

    context = {

        "skill": info,
        "skill_name": skill.name,
        "skill_id": skill.id,

    }

    return render(request, "skill_detail.html", context)
@login_required
def complete_skill(request, skill_id):

    if request.method == "POST":

        skill = Skill.objects.get(id=skill_id)

        Progress.objects.update_or_create(

            user=request.user,

            skill=skill,

            defaults={
                "completed": True
            }

        )

    return redirect("dashboard")