from django.db import models
from django.contrib.auth.models import User


class Career(models.Model):

    name = models.CharField(max_length=100)

    description = models.TextField()

    def __str__(self):
        return self.name


class Skill(models.Model):

    career = models.ForeignKey(
        Career,
        on_delete=models.CASCADE
    )

    name = models.CharField(max_length=100)

    category = models.CharField(max_length=100)

    difficulty = models.CharField(max_length=50)

    estimated_time = models.CharField(max_length=50)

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

    skills = models.ManyToManyField(Skill)

    def __str__(self):
        return self.title