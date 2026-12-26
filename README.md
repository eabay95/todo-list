# To-Do List Application

A command-line task management application written in
Python with persistent JSON storage.

## Features

- Add, view, edit, complete, and delete tasks
- Automatically save tasks between sessions
- Unique task identifiers
- Input validation and error handling
- 15 automated unit tests

## Requirements

- Python 3.8+
- No external dependencies

## Usage

```bash
python3 main.py
```

## Testing

```bash
python3 -m unittest -v
```

## Project Structure

- `main.py` — Command-line interface
- `todo.py` — Task model and business logic
- `storage.py` — JSON persistence
- `test_todo.py` — Automated unit tests

## Concepts

- Object-oriented programming
- CRUD operations
- Data persistence
- Separation of concerns
- Exception handling
- Unit testing