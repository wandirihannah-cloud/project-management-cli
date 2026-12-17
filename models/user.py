
class User:
    def __init__(self, user_id, name, email):
        self.user_id = user_id
        self.name = name
        self.email = email
        self.projects = []

    def add_project(self, project):
        project_id = getattr(project, "project_id", project)

        if not any(
            getattr(p, "project_id", p) == project_id
            for p in self.projects
        ):
            self.projects.append(project)

    def display_projects(self):
        return self.projects

    def to_dict(self):
        return {
            "user_id": self.user_id,
            "name": self.name,
            "email": self.email,
            "projects": [
                getattr(project, "project_id", project)
                for project in self.projects
            ]
        }
