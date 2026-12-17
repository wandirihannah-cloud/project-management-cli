
# Python Project Management CLI Tool

## Description

The Python Project Management CLI Tool is a command-line application that helps users manage projects and tasks. It allows users to create accounts, organize projects, assign tasks, track task completion, and manage contributors.

The application uses Python and JSON for data storage.

## Features

- Add and list users.
- Create and list projects.
- Add and list tasks.
- View tasks belonging to a specific project.
- Mark tasks as completed.
- Add contributors to tasks.
- Delete tasks.
- Save application data using JSON.
- Handle invalid or missing data.
- Automated testing using pytest.

## Technologies Used

- Python
- JSON
- Argparse
- Pytest
- Rich

## Project Structure

```text
python-project-management-cli/
│
├── main.py
├── requirements.txt
├── README.md
│
├── models/
│   ├── __init__.py
│   ├── user.py
│   ├── project.py
│   └── task.py
│
├── utils/
│   ├── __init__.py
│   └── storage.py
│
├── data/
│   └── data.json
│
└── tests/
    └── test_models.py
```

## Installation

1. Clone the repository:

```bash
git clone git@github.com:wandirihannah-cloud/project-management-cli.git
```

2. Navigate into the project folder:

```bash
cd python-project-management-cli
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Run the application using:

```bash
python main.py
```

### User Management

Add a user:

```bash
python main.py add-user --name "Alex" --email "alex@gmail.com"
```

List users:

```bash
python main.py list-users
```

### Project Management

Add a project:

```bash
python main.py add-project --user "Alex" --title "CLI Tool" --description "Build a project tracker"
```

List projects:

```bash
python main.py list-projects
```

### Task Management

Add a task:

```bash
python main.py add-task --project "CLI Tool" --title "Complete documentation"
```

List all tasks:

```bash
python main.py list-tasks
```

List tasks in a project:

```bash
python main.py list-project-tasks --project "CLI Tool"
```

Mark a task as completed:

```bash
python main.py complete-task --task-id 1
```

Add a contributor:

```bash
python main.py add-contributor --task-id 1 --user-id 1
```

Delete a task:

```bash
python main.py delete-task --task-id 1
```

## Running Tests

Run the automated tests using:

```bash
python -m pytest -v
```

## Data Storage

Application data is stored locally in `data/data.json`.

The JSON file stores users, projects, tasks, and contributor information.

## Author

Developed as a Moringa School Software Engineering project.
