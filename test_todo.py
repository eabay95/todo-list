import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from todo import TodoList
from storage import save_tasks, load_tasks


class TestTodoList(unittest.TestCase):

    def setUp(self):
        self.todo = TodoList()

    def test_add_task(self):
        task = self.todo.add_task("Study Python")
        self.assertEqual(task.title, "Study Python")
        self.assertFalse(task.completed)

    def test_unique_ids(self):
        first = self.todo.add_task("Task one")
        second = self.todo.add_task("Task two")
        self.assertNotEqual(first.id, second.id)

    def test_empty_title(self):
        with self.assertRaises(ValueError):
            self.todo.add_task("   ")

    def test_list_tasks(self):
        self.todo.add_task("Task one")
        self.todo.add_task("Task two")
        self.assertEqual(len(self.todo.list_tasks()), 2)

    def test_empty_list(self):
        self.assertEqual(self.todo.list_tasks(), [])

    def test_get_task(self):
        task = self.todo.add_task("Study Python")
        self.assertEqual(self.todo.get_task(task.id), task)

    def test_task_not_found(self):
        with self.assertRaises(ValueError):
            self.todo.get_task(999)

    def test_complete_task(self):
        task = self.todo.add_task("Study Python")
        self.todo.complete_task(task.id)
        self.assertTrue(task.completed)

    def test_edit_task(self):
        task = self.todo.add_task("Old title")
        self.todo.edit_task(task.id, "New title")
        self.assertEqual(task.title, "New title")

    def test_edit_empty_title(self):
        task = self.todo.add_task("Study Python")

        with self.assertRaises(ValueError):
            self.todo.edit_task(task.id, "")

    def test_delete_task(self):
        task = self.todo.add_task("Study Python")
        self.todo.delete_task(task.id)
        self.assertEqual(len(self.todo.list_tasks()), 0)

    def test_delete_nonexistent_task(self):
        with self.assertRaises(ValueError):
            self.todo.delete_task(999)


class TestStorage(unittest.TestCase):

    def test_save_and_load(self):
        with TemporaryDirectory() as directory:
            filename = Path(directory) / "tasks.json"

            todo = TodoList()
            task = todo.add_task("Study Python")
            todo.complete_task(task.id)

            save_tasks(todo, filename)
            loaded = load_tasks(filename)

            self.assertEqual(loaded.tasks, todo.tasks)
            self.assertEqual(loaded.next_id, todo.next_id)

    def test_missing_file(self):
        with TemporaryDirectory() as directory:
            filename = Path(directory) / "missing.json"
            todo = load_tasks(filename)
            self.assertEqual(todo.list_tasks(), [])

    def test_id_persistence(self):
        with TemporaryDirectory() as directory:
            filename = Path(directory) / "tasks.json"

            todo = TodoList()
            task = todo.add_task("Task one")
            todo.delete_task(task.id)

            save_tasks(todo, filename)
            loaded = load_tasks(filename)

            new_task = loaded.add_task("Task two")
            self.assertEqual(new_task.id, 2)


if __name__ == "__main__":
    unittest.main()