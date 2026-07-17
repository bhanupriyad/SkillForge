from django.contrib import admin
from .models import Career, Skill, LearningPhase


@admin.register(Career)
class CareerAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "description",
    )

    search_fields = (
        "name",
    )


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "career",
        "category",
        "difficulty",
        "estimated_time",
    )

    list_filter = (
        "career",
        "difficulty",
        "category",
    )

    search_fields = (
        "name",
        "career__name",
    )


@admin.register(LearningPhase)
class LearningPhaseAdmin(admin.ModelAdmin):

    list_display = (
        "title",
        "career",
        "duration",
        "order",
    )

    list_filter = (
        "career",
    )

    ordering = (
        "career",
        "order",
    )

    search_fields = (
        "title",
    )