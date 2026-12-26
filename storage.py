import json
from dataclasses import asdict
from pathlib import Path

from todo import Task, TodoList


def save_tasks(todo, filename="tasks.json"):
    data = {
        "next_id": todo.next_id,
        "tasks": [asdict(task) for task in todo.tasks]
    }

    with open(filename, "w") as file:
        json.dump(data, file, indent=4)


def load_tasks(filename="tasks.json"):
    todo = TodoList()

    if not Path(filename).exists():
        return todo

    with open(filename, "r") as file:
        data = json.load(file)

    todo.tasks = [Task(**task) for task in data["tasks"]]
    todo.next_id = data["next_id"]

    return todo