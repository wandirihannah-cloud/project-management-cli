
import argparse

from utils.storage import load_data, save_data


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


def main():
    parser = argparse.ArgumentParser(
        description="Python Project Management CLI Tool"
    )

    subparsers = parser.add_subparsers(dest="command")

    add_user_parser = subparsers.add_parser("add-user")
    add_user_parser.add_argument("--name", required=True)
    add_user_parser.add_argument("--email", required=True)
    add_user_parser.set_defaults(func=add_user)

    list_users_parser = subparsers.add_parser("list-users")
    list_users_parser.set_defaults(func=list_users)

    args = parser.parse_args()

    if hasattr(args, "func"):
        args.func(args)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
