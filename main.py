
import argparse
from utils.storage import load_data, save_data


def add_user(args):
    data = load_data()

    if any(u["email"] == args.email for u in data["users"]):
        print("A user with this email already exists.")
        return

    user = {
        "user_id": max([u["user_id"] for u in data["users"]], default=0) + 1,
        "name": args.name,
        "email": args.email,
        "projects": []
    }

    data["users"].append(user)
    save_data(data)
    print("User added successfully!")


def list_users(args):
    data = load_data()

    if not data["users"]:
        print("No users found.")
        return

    for user in data["users"]:
        print(f'ID: {user["user_id"]} | Name: {user["name"]} | Email: {user["email"]}')


def add_project(args):
    data = load_data()

    user = next((u for u in data["users"] if u["name"] == args.user), None)

    if user is None:
        print("User not found.")
        return

    project = {
        "project_id": max([p["project_id"] for p in data["projects"]], default=0) + 1,
        "title": args.title,
        "description": args.description,
        "user_id": user["user_id"],
        "tasks": []
    }

    data["projects"].append(project)
    user["projects"].append(project["project_id"])

    save_data(data)
    print("Project added successfully!")


def list_projects(args):
    data = load_data()

    if not data["projects"]:
        print("No projects found.")
        return

    for project in data["projects"]:
        print(f'ID: {project["project_id"]} | Title: {project["title"]} | Description: {project["description"]}')


def add_task(args):
    data = load_data()

    project = next((p for p in data["projects"] if p["title"] == args.project), None)

    if project is None:
        print("Project not found.")
        return

    task = {
        "task_id": max([t["task_id"] for t in data["tasks"]], default=0) + 1,
        "title": args.title,
        "project_id": project["project_id"],
        "completed": False,
        "contributors": []
    }

    data["tasks"].append(task)
    project["tasks"].append(task["task_id"])

    save_data(data)
    print("Task added successfully!")


def list_tasks(args):
    data = load_data()

    if not data["tasks"]:
        print("No tasks found.")
        return

    for task in data["tasks"]:
        status = "Completed" if task["completed"] else "Pending"
        print(f'ID: {task["task_id"]} | Title: {task["title"]} | Status: {status}')


def list_project_tasks(args):
    data = load_data()

    project = next((p for p in data["projects"] if p["title"] == args.project), None)

    if project is None:
        print("Project not found.")
        return

    tasks = [
        task for task in data["tasks"]
        if task["project_id"] == project["project_id"]
    ]

    if not tasks:
        print("No tasks found for this project.")
        return

    print(f'Tasks for project: {project["title"]}')

    for task in tasks:
        status = "Completed" if task["completed"] else "Pending"
        print(f'ID: {task["task_id"]} | Title: {task["title"]} | Status: {status}')


def complete_task(args):
    data = load_data()

    task = next((t for t in data["tasks"] if t["task_id"] == args.task_id), None)

    if task is None:
        print("Task not found.")
        return

    task["completed"] = True
    save_data(data)
    print("Task marked as completed!")


def add_contributor(args):
    data = load_data()

    task = next((t for t in data["tasks"] if t["task_id"] == args.task_id), None)
    user = next((u for u in data["users"] if u["user_id"] == args.user_id), None)

    if task is None or user is None:
        print("Task or user not found.")
        return

    if args.user_id not in task["contributors"]:
        task["contributors"].append(args.user_id)
        save_data(data)
        print("Contributor added successfully!")
    else:
        print("This user is already a contributor.")


def delete_task(args):
    data = load_data()

    task = next((t for t in data["tasks"] if t["task_id"] == args.task_id), None)

    if task is None:
        print("Task not found.")
        return

    data["tasks"].remove(task)

    for project in data["projects"]:
        if task["task_id"] in project["tasks"]:
            project["tasks"].remove(task["task_id"])

    save_data(data)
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
