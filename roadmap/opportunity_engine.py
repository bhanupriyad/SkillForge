from .models import Career, Skill

class OpportunityEngine:

    def __init__(self, profile):

        self.profile = profile

        self.skills = [
            skill.strip().lower()
            for skill in profile.current_skills.split(",")
            if skill.strip()
        ]

    def get_readiness(self):

        total = 0
        matched = 0

        careers = Career.objects.all()

        for career in careers:

            skills = Skill.objects.filter(career=career)

            total += skills.count()

            for skill in skills:

                if skill.name.lower() in self.skills:
                    matched += 1

        if total == 0:
            return 0

        return round((matched / total) * 100)

    def eligible_roles(self):

        roles = []

        if "python" in self.skills:
            roles.append("Python Intern")

        if "git" in self.skills:
            roles.append("Technical Support Intern")

        if "html" in self.skills:
            roles.append("Frontend Intern")

        if "css" in self.skills:
            roles.append("Web Development Intern")

        return roles

    def recommended_paths(self):

        interests = self.profile.interests.lower()

        paths = []

        if "backend" in interests:
            paths.append("Backend Developer")

        if "frontend" in interests:
            paths.append("Frontend Developer")

        if "ai" in interests:
            paths.append("AI / ML Engineer")

        if "data" in interests:
            paths.append("Data Analyst")

        if "product" in interests:
            paths.append("Product Manager")

        return paths

    def missing_skills(self):

        missing = []

        if "python" in self.skills:

            if "sql" not in self.skills:
                missing.append("SQL")

            if "django" not in self.skills:
                missing.append("Django")

            if "rest api" not in self.skills:
                missing.append("REST APIs")

        return missing