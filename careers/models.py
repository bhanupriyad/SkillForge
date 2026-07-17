from django.db import models


class Career(models.Model):

    name = models.CharField(max_length=100)

    description = models.TextField()

    icon = models.CharField(max_length=20, blank=True)

    def __str__(self):
        return self.name


class Skill(models.Model):

    career = models.ForeignKey(
        Career,
        on_delete=models.CASCADE,
        related_name="skills"
    )

    name = models.CharField(max_length=100)

    category = models.CharField(max_length=100)

    difficulty = models.CharField(max_length=50)

    estimated_time = models.CharField(max_length=50)

    why_learn = models.TextField()

    prerequisites = models.TextField(blank=True)

    resources = models.TextField(blank=True)

    def __str__(self):
        return self.name


class LearningPhase(models.Model):

    career = models.ForeignKey(
        Career,
        on_delete=models.CASCADE,
        related_name="phases"
    )

    title = models.CharField(max_length=100)

    duration = models.CharField(max_length=50)

    goal = models.TextField()

    mini_project = models.CharField(max_length=200)

    order = models.PositiveIntegerField()

    def __str__(self):
        return self.title
