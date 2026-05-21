import tkinter as tk
from tkinter import messagebox
import json
import os

class Task:
    def __init__(self, title, status="Pending"):
        self.title = title
        self.status = status

    def to_dict(self):
        return {
            "title": self.title,
            "status": self.status
        }

class TaskManager:
    def __init__(self):
        self.tasks = []
        self.filename = "tasks.json"
        self.load_tasks()

    def add_task(self, title):
        self.tasks.append(Task(title))
        self.save_tasks()

    def delete_task(self, index):
        del self.tasks[index]
        self.save_tasks()

    def save_tasks(self):
        try:
            data = [task.to_dict() for task in self.tasks]

            with open(self.filename, "w") as file:
                json.dump(data, file, indent=4)

        except Exception as e:
            messagebox.showerror("Error", str(e))

    def load_tasks(self):
        try:
            if os.path.exists(self.filename):
                with open(self.filename, "r") as file:
                    data = json.load(file)

                    for item in data:
                        self.tasks.append(Task(item["title"], item["status"]))

        except Exception as e:
            messagebox.showerror("Error", str(e))

manager = TaskManager()

root = tk.Tk()
root.title("Student Task Manager")
root.geometry("400x400")

title_label = tk.Label(root, text="Student Task Manager", font=("Arial", 16))
title_label.pack(pady=10)

task_entry = tk.Entry(root, width=30)
task_entry.pack(pady=10)

task_listbox = tk.Listbox(root, width=40, height=10)
task_listbox.pack(pady=10)

def refresh_tasks():
    task_listbox.delete(0, tk.END)

    for task in manager.tasks:
        task_listbox.insert(tk.END, f"{task.title} - {task.status}")

def add_task():
    title = task_entry.get()

    if title != "":
        manager.add_task(title)
        refresh_tasks()
        task_entry.delete(0, tk.END)

    else:
        messagebox.showwarning("Warning", "Enter a task!")

def delete_task():
    try:
        selected = task_listbox.curselection()[0]
        manager.delete_task(selected)
        refresh_tasks()

    except:
        messagebox.showwarning("Warning", "Select a task!")

add_button = tk.Button(root, text="Add Task", command=add_task)
add_button.pack(pady=5)

delete_button = tk.Button(root, text="Delete Task", command=delete_task)
delete_button.pack(pady=5)

refresh_tasks()

root.mainloop()
