# Todo List Application

A simple, lightweight todo list application with a graphical user interface built with Python and tkinter.

## Features

✨ **Simple & Intuitive**
- Add new tasks with one click
- Mark tasks as complete
- Delete individual tasks
- Clear all completed tasks at once

🎨 **Clean Interface**
- Modern, easy-to-read design
- Supports Windows, macOS, and Linux
- Responsive layout

💾 **Persistent Storage**
- Tasks are saved to a JSON file
- Your tasks persist between sessions
- No database setup required

## Requirements

- **Python 3.7+**
- **tkinter** (included with Python on Windows and macOS)

**No external dependencies!** This app uses only Python standard library.

## Installation & Setup (Windows)

### Step 1: Check Python Installation

First, verify Python is installed on your system:

1. Press `Win + R` to open the Run dialog
2. Type `cmd` and press Enter
3. In the command prompt, type:
   ```
   python --version
   ```
4. You should see something like `Python 3.9.13` or higher

**Don't have Python?** 
- Download from https://www.python.org/downloads/
- During installation, **CHECK** the box "Add Python to PATH"
- Click "Disable path length limit" at the end

### Step 2: Clone or Download the Repository

**Option A: Using Git (Recommended)**
1. Open command prompt in the folder where you want the project
2. Run:
   ```
   git clone https://github.com/tinglingding-agent-athena/test-repo.git
   cd test-repo
   ```

**Option B: Download as ZIP**
1. Click the green "Code" button on GitHub
2. Select "Download ZIP"
3. Extract the folder to your desired location
4. Open command prompt in that folder

### Step 3: Run the Application

1. Open command prompt in the `test-repo` folder
2. Run:
   ```
   python todolist.py
   ```

The todo list window should open immediately!

## Usage

### Adding a Task
1. Type your task in the input field at the top
2. Press **Enter** or click **+ Add Task**

### Completing a Task
1. Select a task from the list
2. Click **✓ Mark Complete**
3. Completed tasks appear grayed out

### Deleting a Task
1. Select a task from the list
2. Click **🗑 Delete Task**

### Clearing Completed Tasks
1. Click **Clear Completed** to remove all done tasks at once

## File Structure

```
test-repo/
├── todolist.py          # Main application
├── requirements.txt     # Dependencies (none!)
├── README.md           # This file
├── .gitignore          # Git ignore rules
└── tasks.json          # Your saved tasks (created on first run)
```

## Troubleshooting

### "Python is not recognized"
- Python isn't in your PATH. Reinstall Python and check "Add Python to PATH" during setup.

### "No module named 'tkinter'"
- tkinter isn't installed. Reinstall Python and make sure tkinter is selected in the installer.

### Tasks aren't saving
- Make sure you have write permissions in the folder where you're running the app.
- The `tasks.json` file should be created automatically.

### Application won't start
- Make sure Python 3.7+ is installed
- Try running from command prompt to see error messages:
  ```
  python todolist.py
  ```

## Features (Detailed)

### Task Status
- **○** = Not completed
- **✓** = Completed (grayed out)

### Task Persistence
- All tasks are automatically saved to `tasks.json`
- Each task stores:
  - Task description
  - Completion status
  - Creation timestamp

## Development

Want to modify or extend this app? Here are some ideas:

- [ ] Add due dates
- [ ] Add task categories/tags
- [ ] Add priority levels
- [ ] Export tasks to CSV
- [ ] Add a search/filter feature
- [ ] Dark mode theme

## License

This project is open source and available for personal use.

## Support

Having issues? Check the troubleshooting section above or review the code comments in `todolist.py`.

---

**Happy organizing!** 📝
