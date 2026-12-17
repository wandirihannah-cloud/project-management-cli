
class Project:
    def __init__(self, project_id, title, description, user_id):
        self.project_id = project_id
        self.title = title
        self.description = description
        self.user_id = user_id
        self.tasks = []

    def add_task(self, task):
        task_id = getattr(task, "task_id", task)

        if not any(
            getattr(t, "task_id", t) == task_id
            for t in self.tasks
        ):
            self.tasks.append(task)

    def display_tasks(self):
        return self.tasks

    def to_dict(self):
        return {
            "project_id": self.project_id,
            "title": self.title,
            "description": self.description,
            "user_id": self.user_id,
            "tasks": [
                getattr(task, "task_id", task)
                for task in self.tasks
            ]
        }
