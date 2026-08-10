from django.db import models
from django.contrib.auth.models import User


class Career(models.Model):

    name = models.CharField(max_length=100)

    description = models.TextField()

    def __str__(self):
        return self.name


class LearningPhase(models.Model):

    career = models.ForeignKey(
        Career,
        on_delete=models.CASCADE
    )

    title = models.CharField(max_length=100)

    duration = models.CharField(max_length=50)

    goal = models.TextField()

    mini_project = models.TextField()

    order = models.IntegerField()

    def __str__(self):
        return self.title


class Skill(models.Model):

    career = models.ForeignKey(
        Career,
        on_delete=models.CASCADE
    )

    phase = models.ForeignKey(
        LearningPhase,
        on_delete=models.CASCADE,
        related_name="skills"
    )

    name = models.CharField(max_length=100)

    category = models.CharField(max_length=100)

    difficulty = models.CharField(max_length=50)

    estimated_time = models.CharField(max_length=50)

    description = models.TextField(blank=True)

    completed = models.BooleanField(default=False)

    def __str__(self):
        return self.name


class Progress(models.Model):

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    skill = models.ForeignKey(
        Skill,
        on_delete=models.CASCADE
    )

    completed = models.BooleanField(default=False)

    completed_at = models.DateTimeField(
        auto_now=True
    )

    def __str__(self):
        return f"{self.user.username} - {self.skill.name}"


class UserProfile(models.Model):

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )

    full_name = models.CharField(max_length=100)

    branch = models.CharField(max_length=100)

    year = models.IntegerField()

    current_skills = models.TextField()

    interests = models.TextField()

    study_hours = models.IntegerField()

    goal = models.CharField(max_length=100)

    def __str__(self):
        return self.full_name


class CareerOpportunity(models.Model):

    career = models.ForeignKey(
        Career,
        on_delete=models.CASCADE,
        related_name="opportunities"
    )

    title = models.CharField(max_length=100)

    level = models.CharField(max_length=50)

    description = models.TextField()

    min_readiness = models.IntegerField(default=0)

    def __str__(self):
        return self.title