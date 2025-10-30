#!/usr/bin/env python3
"""
Simple Terminal Todo List Application
A basic command-line todo list manager with persistent storage.
"""

import json
import os
import sys
from datetime import datetime


class TodoList:
    def __init__(self, filename="todos.json"):
        self.filename = filename
        self.todos = self.load_todos()

    def load_todos(self):
        """Load todos from JSON file."""
        if os.path.exists(self.filename):
            try:
                with open(self.filename, 'r') as f:
                    return json.load(f)
            except json.JSONDecodeError:
                return []
        return []

    def save_todos(self):
        """Save todos to JSON file."""
        with open(self.filename, 'w') as f:
            json.dump(self.todos, f, indent=2)

    def add_todo(self, task):
        """Add a new todo item."""
        todo = {
            'id': len(self.todos) + 1,
            'task': task,
            'completed': False,
            'created_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        }
        self.todos.append(todo)
        self.save_todos()
        print(f"✓ Added: {task}")

    def list_todos(self):
        """List all todos."""
        if not self.todos:
            print("No todos yet! Add one with: python todo.py add 'Your task'")
            return

        print("\n" + "="*60)
        print("TODO LIST".center(60))
        print("="*60 + "\n")

        for todo in self.todos:
            status = "✓" if todo['completed'] else "○"
            task_display = f"\033[9m{todo['task']}\033[0m" if todo['completed'] else todo['task']
            print(f"{status} [{todo['id']}] {task_display}")

        print("\n" + "="*60)
        completed = sum(1 for t in self.todos if t['completed'])
        print(f"Total: {len(self.todos)} | Completed: {completed} | Pending: {len(self.todos) - completed}")
        print("="*60 + "\n")

    def complete_todo(self, todo_id):
        """Mark a todo as completed."""
        for todo in self.todos:
            if todo['id'] == todo_id:
                todo['completed'] = True
                self.save_todos()
                print(f"✓ Completed: {todo['task']}")
                return
        print(f"✗ Todo #{todo_id} not found")

    def delete_todo(self, todo_id):
        """Delete a todo item."""
        for i, todo in enumerate(self.todos):
            if todo['id'] == todo_id:
                deleted_task = todo['task']
                self.todos.pop(i)
                # Reindex remaining todos
                for j, t in enumerate(self.todos):
                    t['id'] = j + 1
                self.save_todos()
                print(f"✓ Deleted: {deleted_task}")
                return
        print(f"✗ Todo #{todo_id} not found")

    def clear_completed(self):
        """Remove all completed todos."""
        initial_count = len(self.todos)
        self.todos = [t for t in self.todos if not t['completed']]
        # Reindex
        for i, t in enumerate(self.todos):
            t['id'] = i + 1
        self.save_todos()
        cleared = initial_count - len(self.todos)
        print(f"✓ Cleared {cleared} completed todo(s)")


def print_help():
    """Print usage instructions."""
    help_text = """
╔══════════════════════════════════════════════════════════════╗
║               TERMINAL TODO LIST - HELP                      ║
╚══════════════════════════════════════════════════════════════╝

USAGE:
  python todo.py <command> [arguments]

COMMANDS:
  add <task>        Add a new todo
  list              List all todos
  complete <id>     Mark a todo as completed
  delete <id>       Delete a todo
  clear             Clear all completed todos
  help              Show this help message

EXAMPLES:
  python todo.py add "Buy groceries"
  python todo.py list
  python todo.py complete 1
  python todo.py delete 2
  python todo.py clear

"""
    print(help_text)


def main():
    todo_list = TodoList()

    if len(sys.argv) < 2:
        todo_list.list_todos()
        return

    command = sys.argv[1].lower()

    if command == "add":
        if len(sys.argv) < 3:
            print("✗ Error: Please provide a task description")
            print("Usage: python todo.py add 'Your task'")
        else:
            task = " ".join(sys.argv[2:])
            todo_list.add_todo(task)

    elif command == "list":
        todo_list.list_todos()

    elif command == "complete":
        if len(sys.argv) < 3:
            print("✗ Error: Please provide a todo ID")
            print("Usage: python todo.py complete <id>")
        else:
            try:
                todo_id = int(sys.argv[2])
                todo_list.complete_todo(todo_id)
            except ValueError:
                print("✗ Error: Todo ID must be a number")

    elif command == "delete":
        if len(sys.argv) < 3:
            print("✗ Error: Please provide a todo ID")
            print("Usage: python todo.py delete <id>")
        else:
            try:
                todo_id = int(sys.argv[2])
                todo_list.delete_todo(todo_id)
            except ValueError:
                print("✗ Error: Todo ID must be a number")

    elif command == "clear":
        todo_list.clear_completed()

    elif command == "help":
        print_help()

    else:
        print(f"✗ Unknown command: {command}")
        print("Run 'python todo.py help' for usage instructions")


if __name__ == "__main__":
    main()
