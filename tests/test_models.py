
from models.user import User
from models.project import Project
from models.task import Task


def test_user_creation():
    user = User(1, "Alex", "alex@gmail.com")

    assert user.user_id == 1
    assert user.name == "Alex"
    assert user.email == "alex@gmail.com"
    assert user.projects == []


def test_user_add_project():
    user = User(1, "Alex", "alex@gmail.com")

    user.add_project(1)

    assert user.display_projects() == [1]


def test_project_creation():
    project = Project(1, "CLI Tool", "Project tracker", 1)

    assert project.project_id == 1
    assert project.title == "CLI Tool"
    assert project.description == "Project tracker"
    assert project.user_id == 1
    assert project.tasks == []


def test_project_add_task():
    project = Project(1, "CLI Tool", "Project tracker", 1)

    project.add_task(1)

    assert project.display_tasks() == [1]


def test_task_creation():
    task = Task(1, "Create CLI", 1)

    assert task.task_id == 1
    assert task.title == "Create CLI"
    assert task.project_id == 1
    assert task.completed is False
    assert task.contributors == []


def test_mark_task_complete():
    task = Task(1, "Create CLI", 1)

    task.mark_complete()

    assert task.completed is True


def test_add_contributor():
    task = Task(1, "Create CLI", 1)

    task.add_contributor(2)

    assert task.contributors == [2]


def test_prevent_duplicate_contributors():
    task = Task(1, "Create CLI", 1)

    task.add_contributor(2)
    task.add_contributor(2)

    assert task.contributors == [2]
