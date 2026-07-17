from careers.models import Career, Skill, LearningPhase


class RoadmapEngine:

    def __init__(self, career_name, user_skills):

        self.career = Career.objects.get(name=career_name)

        cleaned = user_skills.replace(",", "\n")

        self.user_skills = [
            skill.strip().lower()
            for skill in cleaned.split("\n")
            if skill.strip()
        ]

    def get_required_skills(self):

        return Skill.objects.filter(
            career=self.career
        )

    def get_known_skills(self):

        known = []

        for skill in self.get_required_skills():

            if skill.name.lower() in self.user_skills:
                known.append(skill.name)

        return known

    def get_missing_skills(self):

        missing = []

        for skill in self.get_required_skills():

            if skill.name.lower() not in self.user_skills:
                missing.append(skill.name)

        return missing

    def readiness_score(self):

        total = self.get_required_skills().count()

        if total == 0:
            return 0

        return round(
            len(self.get_known_skills()) * 100 / total
        )

    def get_phases(self):

        return LearningPhase.objects.filter(
            career=self.career
        ).order_by("order")