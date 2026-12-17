
import argparse

from models.user import User
from models.project import Project
from models.task import Task
from utils.storage import load_data, save_data


def get_models():
    data = load_data()

    users = {
        item["user_id"]: User(
            item["user_id"], item["name"], item["email"]
        )
        for item in data["users"]
    }

    projects = {
        item["project_id"]: Project(
            item["project_id"],
            item["title"],
            item["description"],
            item["user_id"]
        )
        for item in data["projects"]
    }

    tasks = {
        item["task_id"]: Task(
            item["task_id"],
            item["title"],
            item["project_id"]
        )
        for item in data["tasks"]
    }

    for item in data["tasks"]:
        task = tasks[item["task_id"]]
        task.completed = item.get("completed", False)
        task.contributors = item.get("contributors", [])

    for item in data["projects"]:
        project = projects[item["project_id"]]

        for task_id in item.get("tasks", []):
            if task_id in tasks:
                project.add_task(tasks[task_id])

    for item in data["users"]:
        user = users[item["user_id"]]

        for project_id in item.get("projects", []):
            if project_id in projects:
                user.add_project(projects[project_id])

    return data, users, projects, tasks


def save_models(data, users, projects, tasks):
    data["users"] = [user.to_dict() for user in users.values()]
    data["projects"] = [project.to_dict() for project in projects.values()]
    data["tasks"] = [task.to_dict() for task in tasks.values()]

    return save_data(data)


def add_user(args):
    data, users, projects, tasks = get_models()

    if any(user.email == args.email for user in users.values()):
        print("A user with this email already exists.")
        return

    user_id = max(users.keys(), default=0) + 1

    user = User(user_id, args.name, args.email)
    users[user_id] = user

    save_models(data, users, projects, tasks)
    print("User added successfully!")


def list_users(args):
    data, users, projects, tasks = get_models()

    if not users:
        print("No users found.")
        return

    for user in users.values():
        print(f"ID: {user.user_id} | Name: {user.name} | Email: {user.email}")


def add_project(args):
    data, users, projects, tasks = get_models()

    user = next(
        (u for u in users.values() if u.name == args.user),
        None
    )

    if user is None:
        print("User not found.")
        return

    project_id = max(projects.keys(), default=0) + 1

    project = Project(
        project_id,
        args.title,
        args.description,
        user.user_id
    )

    projects[project_id] = project
    user.add_project(project)

    save_models(data, users, projects, tasks)
    print("Project added successfully!")


def list_projects(args):
    data, users, projects, tasks = get_models()

    if not projects:
        print("No projects found.")
        return

    for project in projects.values():
        print(
            f"ID: {project.project_id} | "
            f"Title: {project.title} | "
            f"Description: {project.description}"
        )


def list_user_projects(args):
    data, users, projects, tasks = get_models()

    user = next(
        (u for u in users.values() if u.name == args.user),
        None
    )

    if user is None:
        print("User not found.")
        return

    if not user.projects:
        print("This user has no projects.")
        return

    print(f"Projects belonging to {user.name}:")

    for project in user.display_projects():
        print(
            f"ID: {project.project_id} | "
            f"Title: {project.title} | "
            f"Description: {project.description}"
        )


def add_task(args):
    data, users, projects, tasks = get_models()

    project = next(
        (p for p in projects.values() if p.title == args.project),
        None
    )

    if project is None:
        print("Project not found.")
        return

    task_id = max(tasks.keys(), default=0) + 1
    task = Task(task_id, args.title, project.project_id)

    tasks[task_id] = task
    project.add_task(task)

    save_models(data, users, projects, tasks)
    print("Task added successfully!")


def list_tasks(args):
    data, users, projects, tasks = get_models()

    if not tasks:
        print("No tasks found.")
        return

    for task in tasks.values():
        status = "Completed" if task.completed else "Pending"
        print(f"ID: {task.task_id} | Title: {task.title} | Status: {status}")


def list_project_tasks(args):
    data, users, projects, tasks = get_models()

    project = next(
        (p for p in projects.values() if p.title == args.project),
        None
    )

    if project is None:
        print("Project not found.")
        return

    if not project.tasks:
        print("No tasks found for this project.")
        return

    for task in project.display_tasks():
        status = "Completed" if task.completed else "Pending"
        print(f"ID: {task.task_id} | Title: {task.title} | Status: {status}")


def complete_task(args):
    data, users, projects, tasks = get_models()

    task = tasks.get(args.task_id)

    if task is None:
        print("Task not found.")
        return

    task.mark_complete()
    save_models(data, users, projects, tasks)
    print("Task marked as completed!")


def add_contributor(args):
    data, users, projects, tasks = get_models()

    task = tasks.get(args.task_id)
    user = users.get(args.user_id)

    if task is None or user is None:
        print("Task or user not found.")
        return

    task.add_contributor(user.user_id)

    save_models(data, users, projects, tasks)
    print("Contributor added successfully!")


def delete_task(args):
    data, users, projects, tasks = get_models()

    task = tasks.get(args.task_id)

    if task is None:
        print("Task not found.")
        return

    del tasks[args.task_id]

    for project in projects.values():
        project.tasks = [
            item for item in project.tasks
            if item.task_id != args.task_id
        ]

    save_models(data, users, projects, tasks)
    print("Task deleted successfully!")


def main():
    parser = argparse.ArgumentParser(
        description="Python Project Management CLI Tool"
    )

    subparsers = parser.add_subparsers(dest="command")

    p = subparsers.add_parser("add-user")
    p.add_argument("--name", required=True)
    p.add_argument("--email", required=True)
    p.set_defaults(func=add_user)

    p = subparsers.add_parser("list-users")
    p.set_defaults(func=list_users)

    p = subparsers.add_parser("add-project")
    p.add_argument("--user", required=True)
    p.add_argument("--title", required=True)
    p.add_argument("--description", default="No description")
    p.set_defaults(func=add_project)

    p = subparsers.add_parser("list-projects")
    p.set_defaults(func=list_projects)

    p = subparsers.add_parser("list-user-projects")
    p.add_argument("--user", required=True)
    p.set_defaults(func=list_user_projects)

    p = subparsers.add_parser("add-task")
    p.add_argument("--project", required=True)
    p.add_argument("--title", required=True)
    p.set_defaults(func=add_task)

    p = subparsers.add_parser("list-tasks")
    p.set_defaults(func=list_tasks)

    p = subparsers.add_parser("list-project-tasks")
    p.add_argument("--project", required=True)
    p.set_defaults(func=list_project_tasks)

    p = subparsers.add_parser("complete-task")
    p.add_argument("--task-id", type=int, required=True)
    p.set_defaults(func=complete_task)

    p = subparsers.add_parser("add-contributor")
    p.add_argument("--task-id", type=int, required=True)
    p.add_argument("--user-id", type=int, required=True)
    p.set_defaults(func=add_contributor)

    p = subparsers.add_parser("delete-task")
    p.add_argument("--task-id", type=int, required=True)
    p.set_defaults(func=delete_task)

    args = parser.parse_args()

    if hasattr(args, "func"):
        args.func(args)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
