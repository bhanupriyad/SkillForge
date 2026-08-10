from django.core.management.base import BaseCommand

from roadmap.models import Career, Skill, LearningPhase


class Command(BaseCommand):

    help = "Seeds the database with initial SkillForge data"

    def handle(self, *args, **kwargs):

        career, created = Career.objects.get_or_create(

            name="Backend Developer",

            defaults={
                "description": "Build scalable web applications using Django and Python."
            }

        )

        if created:
            self.stdout.write(
                self.style.SUCCESS("Career created successfully.")
            )
        else:
            self.stdout.write(
                self.style.WARNING("Career already exists.")
            )

        phase1, _ = LearningPhase.objects.get_or_create(

            career=career,

            order=1,

            defaults={

                "title": "Programming Fundamentals",

                "duration": "6 Weeks",

                "goal": "Learn Python, Git and SQL fundamentals.",

                "mini_project": "Student Management System"

            }

        )

        phase2, _ = LearningPhase.objects.get_or_create(

            career=career,

            order=2,

            defaults={

                "title": "Backend Development",

                "duration": "6 Weeks",

                "goal": "Master Django and REST APIs.",

                "mini_project": "Blog Application"

            }

        )

        phase3, _ = LearningPhase.objects.get_or_create(

            career=career,

            order=3,

            defaults={

                "title": "Deployment",

                "duration": "5 Weeks",

                "goal": "Deploy Django applications using Docker and AWS.",

                "mini_project": "Deploy SkillForge"

            }

        )

        self.stdout.write(
            self.style.SUCCESS("Learning Phases seeded successfully.")
        )

        skills = [

            ("Python", phase1, "Programming", "Beginner", "3 Weeks"),

            ("Git", phase1, "Tools", "Beginner", "1 Week"),

            ("SQL", phase1, "Database", "Beginner", "2 Weeks"),

            ("Django", phase2, "Backend", "Intermediate", "4 Weeks"),

            ("REST API", phase2, "Backend", "Intermediate", "2 Weeks"),

            ("Docker", phase3, "DevOps", "Intermediate", "2 Weeks"),

            ("AWS", phase3, "Cloud", "Advanced", "3 Weeks"),

        ]

        for name, phase, category, difficulty, estimated_time in skills:

            Skill.objects.get_or_create(

                career=career,

                phase=phase,

                name=name,

                defaults={

                    "category": category,

                    "difficulty": difficulty,

                    "estimated_time": estimated_time,

                    "description": ""

                }

            )

        self.stdout.write(
            self.style.SUCCESS("Skills seeded successfully.")
        )

        self.stdout.write(
            self.style.SUCCESS("SkillForge database seeded successfully!")
        )