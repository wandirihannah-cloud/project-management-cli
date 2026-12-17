
import argparse

from utils.storage import load_data, save_data


# ADD USER
def add_user(args):
    data = load_data()

    user = {
        "user_id": len(data["users"]) + 1,
        "name": args.name,
        "email": args.email,
        "projects": []
    }

    data["users"].append(user)
    save_data(data)

    print("User added successfully!")


# LIST USERS
def list_users(args):
    data = load_data()

    if not data["users"]:
        print("No users found.")
        return

    for user in data["users"]:
        print(
            "ID:", user["user_id"],
            "| Name:", user["name"],
            "| Email:", user["email"]
        )


# ADD PROJECT
def add_project(args):
    data = load_data()

    user = next(
        (user for user in data["users"] if user["name"] == args.user),
        None
    )

    if user is None:
        print("User not found.")
        return

    project = {
        "project_id": len(data["projects"]) + 1,
        "title": args.title,
        "description": args.description,
        "user_id": user["user_id"],
        "tasks": []
    }

    data["projects"].append(project)
    user["projects"].append(project["project_id"])

    save_data(data)

    print("Project added successfully!")


# LIST PROJECTS
def list_projects(args):
    data = load_data()

    if not data["projects"]:
        print("No projects found.")
        return

    for project in data["projects"]:
        print(
            "ID:", project["project_id"],
            "| Title:", project["title"],
            "| Description:", project["description"]
        )


# MAIN CLI
def main():
    parser = argparse.ArgumentParser(
        description="Python Project Management CLI Tool"
    )

    subparsers = parser.add_subparsers(dest="command")

    # User commands
    add_user_parser = subparsers.add_parser("add-user")
    add_user_parser.add_argument("--name", required=True)
    add_user_parser.add_argument("--email", required=True)
    add_user_parser.set_defaults(func=add_user)

    list_users_parser = subparsers.add_parser("list-users")
    list_users_parser.set_defaults(func=list_users)

    # Project commands
    add_project_parser = subparsers.add_parser("add-project")
    add_project_parser.add_argument("--user", required=True)
    add_project_parser.add_argument("--title", required=True)
    add_project_parser.add_argument(
        "--description",
        default="No description"
    )
    add_project_parser.set_defaults(func=add_project)

    list_projects_parser = subparsers.add_parser("list-projects")
    list_projects_parser.set_defaults(func=list_projects)

    args = parser.parse_args()

    if hasattr(args, "func"):
        args.func(args)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()

