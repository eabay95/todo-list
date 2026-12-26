from dataclasses import dataclass

@dataclass
class Task:
    id: int
    title: str
    completed: bool = False

class TodoList:
    def __init__(self):
        self.tasks = []
        self.next_id = 1

    def add_task(self, title):
        if not title.strip():
            raise ValueError("Task title cannot be empty")

        task = Task(self.next_id, title.strip())
        self.tasks.append(task)
        self.next_id += 1

        return task

    def list_tasks(self):
        return self.tasks.copy()

    def get_task(self, task_id):
        for task in self.tasks:
            if task.id == task_id:
                return task

        raise ValueError("Task not found")

    def complete_task(self, task_id):
        task = self.get_task(task_id)
        task.completed = True
        return task

    def edit_task(self, task_id, title):
        if not title.strip():
            raise ValueError("Task title cannot be empty")

        task = self.get_task(task_id)
        task.title = title.strip()
        return task

    def delete_task(self, task_id):
        task = self.get_task(task_id)
        self.tasks.remove(task)