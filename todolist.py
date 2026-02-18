#!/usr/bin/env python3
"""
Simple Todolist Application with GUI
Built with tkinter for cross-platform compatibility
"""

import tkinter as tk
from tkinter import messagebox, scrolledtext
import json
import os
from datetime import datetime


class TodoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Todo List")
        self.root.geometry("500x600")
        self.root.resizable(True, True)
        
        self.tasks_file = "tasks.json"
        self.tasks = self.load_tasks()
        
        self.setup_ui()
        self.refresh_task_list()
    
    def setup_ui(self):
        """Setup the user interface"""
        # Title
        title_frame = tk.Frame(self.root, bg="#2c3e50", height=50)
        title_frame.pack(fill=tk.X)
        
        title_label = tk.Label(
            title_frame,
            text="📝 My Todo List",
            font=("Helvetica", 20, "bold"),
            bg="#2c3e50",
            fg="white"
        )
        title_label.pack(pady=10)
        
        # Input frame
        input_frame = tk.Frame(self.root, bg="#ecf0f1", padx=10, pady=10)
        input_frame.pack(fill=tk.X)
        
        tk.Label(
            input_frame,
            text="Add a new task:",
            font=("Helvetica", 10),
            bg="#ecf0f1"
        ).pack(anchor=tk.W)
        
        self.task_input = tk.Entry(
            input_frame,
            font=("Helvetica", 11),
            width=40
        )
        self.task_input.pack(fill=tk.X, pady=(5, 10))
        self.task_input.bind("<Return>", lambda e: self.add_task())
        
        button_frame = tk.Frame(input_frame, bg="#ecf0f1")
        button_frame.pack(fill=tk.X)
        
        tk.Button(
            button_frame,
            text="+ Add Task",
            command=self.add_task,
            bg="#27ae60",
            fg="white",
            font=("Helvetica", 10, "bold"),
            padx=15,
            pady=5
        ).pack(side=tk.LEFT, padx=5)
        
        tk.Button(
            button_frame,
            text="Clear Completed",
            command=self.clear_completed,
            bg="#e74c3c",
            fg="white",
            font=("Helvetica", 10),
            padx=10,
            pady=5
        ).pack(side=tk.LEFT, padx=5)
        
        # Task list frame
        list_frame = tk.Frame(self.root)
        list_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        tk.Label(
            list_frame,
            text="Your Tasks:",
            font=("Helvetica", 11, "bold")
        ).pack(anchor=tk.W, pady=(0, 5))
        
        # Scrollable task list
        self.task_listbox = tk.Listbox(
            list_frame,
            font=("Helvetica", 10),
            height=15,
            bg="white",
            relief=tk.SUNKEN,
            borderwidth=1
        )
        self.task_listbox.pack(fill=tk.BOTH, expand=True)
        
        scrollbar = tk.Scrollbar(list_frame, command=self.task_listbox.yview)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.task_listbox.config(yscrollcommand=scrollbar.set)
        
        # Control buttons
        control_frame = tk.Frame(self.root, bg="#ecf0f1", padx=10, pady=10)
        control_frame.pack(fill=tk.X)
        
        tk.Button(
            control_frame,
            text="✓ Mark Complete",
            command=self.mark_complete,
            bg="#3498db",
            fg="white",
            font=("Helvetica", 10),
            padx=10
        ).pack(side=tk.LEFT, padx=5)
        
        tk.Button(
            control_frame,
            text="🗑 Delete Task",
            command=self.delete_task,
            bg="#e74c3c",
            fg="white",
            font=("Helvetica", 10),
            padx=10
        ).pack(side=tk.LEFT, padx=5)
        
        tk.Button(
            control_frame,
            text="Refresh",
            command=self.refresh_task_list,
            bg="#95a5a6",
            fg="white",
            font=("Helvetica", 10),
            padx=10
        ).pack(side=tk.RIGHT, padx=5)
    
    def add_task(self):
        """Add a new task"""
        task_text = self.task_input.get().strip()
        
        if not task_text:
            messagebox.showwarning("Empty Task", "Please enter a task description")
            return
        
        new_task = {
            "id": len(self.tasks),
            "text": task_text,
            "completed": False,
            "created": datetime.now().isoformat()
        }
        
        self.tasks.append(new_task)
        self.save_tasks()
        self.task_input.delete(0, tk.END)
        self.refresh_task_list()
        messagebox.showinfo("Success", "Task added!")
    
    def mark_complete(self):
        """Mark selected task as complete"""
        selection = self.task_listbox.curselection()
        
        if not selection:
            messagebox.showwarning("No Selection", "Please select a task")
            return
        
        task_index = selection[0]
        self.tasks[task_index]["completed"] = True
        self.save_tasks()
        self.refresh_task_list()
    
    def delete_task(self):
        """Delete selected task"""
        selection = self.task_listbox.curselection()
        
        if not selection:
            messagebox.showwarning("No Selection", "Please select a task")
            return
        
        task_index = selection[0]
        deleted_task = self.tasks.pop(task_index)
        self.save_tasks()
        self.refresh_task_list()
        messagebox.showinfo("Deleted", f"Task removed: {deleted_task['text']}")
    
    def clear_completed(self):
        """Remove all completed tasks"""
        completed_count = sum(1 for t in self.tasks if t["completed"])
        
        if completed_count == 0:
            messagebox.showinfo("Info", "No completed tasks to clear")
            return
        
        self.tasks = [t for t in self.tasks if not t["completed"]]
        self.save_tasks()
        self.refresh_task_list()
        messagebox.showinfo("Cleared", f"Removed {completed_count} completed task(s)")
    
    def refresh_task_list(self):
        """Refresh the task list display"""
        self.task_listbox.delete(0, tk.END)
        
        if not self.tasks:
            self.task_listbox.insert(tk.END, "No tasks yet. Add one to get started!")
            return
        
        for i, task in enumerate(self.tasks):
            status = "✓" if task["completed"] else "○"
            display_text = f"{status} {task['text']}"
            self.task_listbox.insert(tk.END, display_text)
            
            # Style completed tasks
            if task["completed"]:
                self.task_listbox.itemconfig(i, fg="#95a5a6")
    
    def save_tasks(self):
        """Save tasks to JSON file"""
        with open(self.tasks_file, "w") as f:
            json.dump(self.tasks, f, indent=2)
    
    def load_tasks(self):
        """Load tasks from JSON file"""
        if os.path.exists(self.tasks_file):
            try:
                with open(self.tasks_file, "r") as f:
                    return json.load(f)
            except json.JSONDecodeError:
                return []
        return []


if __name__ == "__main__":
    root = tk.Tk()
    app = TodoApp(root)
    root.mainloop()
