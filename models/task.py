
class Task:
    def __init__(self, task_id, title, project_id):
        self.task_id = task_id
        self.title = title
        self.project_id = project_id
        self.completed = False
        self.contributors = []

    def mark_complete(self):
        self.completed = True

    def mark_pending(self):
        self.completed = False

    def add_contributor(self, user_id):
        if user_id not in self.contributors:
            self.contributors.append(user_id)

    def to_dict(self):
        return {
            "task_id": self.task_id,
            "title": self.title,
            "project_id": self.project_id,
            "completed": self.completed,
            "contributors": self.contributors
        }
