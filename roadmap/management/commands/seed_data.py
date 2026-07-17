from django.core.management.base import BaseCommand

from roadmap.models import Career, Skill, LearningPhase


class Command(BaseCommand):

    help = "Seed SkillForge database"

    def handle(self, *args, **kwargs):

        LearningPhase.objects.all().delete()
        Skill.objects.all().delete()
        Career.objects.all().delete()

        self.stdout.write(
            self.style.WARNING("Old data deleted.")
        )