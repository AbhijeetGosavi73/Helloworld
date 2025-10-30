# Terminal Todo List

A simple, lightweight command-line todo list application with persistent storage.

## Features

- ✅ Add new todos
- 📋 List all todos with status
- ✓ Mark todos as complete
- 🗑️ Delete individual todos
- 🧹 Clear all completed todos
- 💾 Persistent storage (JSON file)
- 🎨 Clean, formatted terminal output

## Requirements

- Python 3.6 or higher

## Installation

1. Clone this repository
2. Make the script executable (optional):
   ```bash
   chmod +x todo.py
   ```

## Usage

### Add a new todo
```bash
python todo.py add "Buy groceries"
python todo.py add "Complete project report"
```

### List all todos
```bash
python todo.py list
# Or simply:
python todo.py
```

### Mark a todo as complete
```bash
python todo.py complete 1
```

### Delete a todo
```bash
python todo.py delete 2
```

### Clear all completed todos
```bash
python todo.py clear
```

### Show help
```bash
python todo.py help
```

## Examples

```bash
# Add some todos
$ python todo.py add "Write documentation"
✓ Added: Write documentation

$ python todo.py add "Review pull requests"
✓ Added: Review pull requests

# List all todos
$ python todo.py list

============================================================
                        TODO LIST
============================================================

○ [1] Write documentation
○ [2] Review pull requests

============================================================
Total: 2 | Completed: 0 | Pending: 2
============================================================

# Complete a todo
$ python todo.py complete 1
✓ Completed: Write documentation

# List shows completed item
$ python todo.py list

============================================================
                        TODO LIST
============================================================

✓ [1] Write documentation
○ [2] Review pull requests

============================================================
Total: 2 | Completed: 1 | Pending: 1
============================================================
```

## Data Storage

Todos are stored in a `todos.json` file in the same directory as the script. This file is automatically created when you add your first todo.

## License

MIT
