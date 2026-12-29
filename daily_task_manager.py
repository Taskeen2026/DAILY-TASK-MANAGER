
import tkinter as tk
from tkinter import messagebox
import json
import os

FILE_NAME = "tasks.json"
tasks = []

# Pink and Black Theme
BG = "#F8D5E2"
PINK = "#E9A9C2"
DARK_PINK = "#D982A5"
BOX_PINK = "#F2BDD1"
TEXT = "#171217"
BLACK = "#242024"
GREEN = "#B5D8BD"
RED = "#E7A1A1"
LIGHT_PINK = "#EFC1D2"


# Load saved tasks
def load_tasks():
    global tasks

    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                tasks = json.load(file)
        except (json.JSONDecodeError, OSError):
            tasks = []


# Save tasks
def save_tasks():
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file, indent=4)


# Update task list
def update_list():
    task_list.delete(0, tk.END)

    for task in tasks:
        status = "✓" if task["completed"] else "○"
        task_list.insert(
            tk.END, f"  {status}   {task['name']}"
        )

    total = len(tasks)
    completed = sum(1 for task in tasks if task["completed"])

    total_label.config(text=f"Total Tasks: {total}")
    completed_label.config(text=f"Completed: {completed}")


# Add task
def add_task(event=None):
    task = task_entry.get().strip()

    if not task:
        messagebox.showwarning(
            "Empty Task", "Please enter a task first!"
        )
        return

    tasks.append({
        "name": task,
        "completed": False
    })

    save_tasks()
    update_list()

    task_entry.delete(0, tk.END)
    task_entry.focus()


# Mark task as done
def mark_done():
    selected = task_list.curselection()

    if not selected:
        messagebox.showwarning(
            "Select Task", "Please select a task first!"
        )
        return

    index = selected[0]
    tasks[index]["completed"] = not tasks[index]["completed"]

    save_tasks()
    update_list()


# Delete selected task
def delete_task():
    selected = task_list.curselection()

    if not selected:
        messagebox.showwarning(
            "Select Task", "Please select a task first!"
        )
        return

    index = selected[0]
    tasks.pop(index)

    save_tasks()
    update_list()


# Clear completed tasks
def clear_completed():
    global tasks

    tasks = [
        task for task in tasks
        if not task["completed"]
    ]

    save_tasks()
    update_list()


# Clear all tasks
def clear_all():
    global tasks

    if not tasks:
        messagebox.showinfo(
            "Information", "There are no tasks to delete!"
        )
        return

    answer = messagebox.askyesno(
        "Clear All Tasks",
        "Are you sure you want to delete all tasks?"
    )

    if answer:
        tasks = []
        save_tasks()
        update_list()


# Main Window
load_tasks()

root = tk.Tk()
root.title("Daily Task Manager")
root.geometry("520x700")
root.resizable(False, False)
root.configure(bg=BG)


# Heading
heading = tk.Label(
    root,
    text="DAILY TASK MANAGER",
    font=("Arial", 22, "bold"),
    fg=BLACK,
    bg=BG
)
heading.pack(pady=(25, 5))


subtitle = tk.Label(
    root,
    text="Organize your day. Complete your goals.",
    font=("Arial", 10),
    fg="#634451",
    bg=BG
)
subtitle.pack(pady=5)


# Input Section
input_frame = tk.Frame(root, bg=BG)
input_frame.pack(pady=20)

task_entry = tk.Entry(
    input_frame,
    font=("Arial", 12),
    bg=BOX_PINK,
    fg=BLACK,
    insertbackground=BLACK,
    relief="flat",
    width=35
)
task_entry.pack(ipady=11)

task_entry.bind("<Return>", add_task)


# Button Design
def make_button(parent, text, color, command, width=13):
    return tk.Button(
        parent,
        text=text,
        font=("Arial", 10, "bold"),
        bg=color,
        fg=BLACK,
        activebackground=DARK_PINK,
        activeforeground=BLACK,
        relief="flat",
        command=command,
        cursor="hand2",
        width=width,
        pady=9
    )


# Add Button
make_button(
    root, "+ ADD NEW TASK", DARK_PINK, add_task, 23
).pack(pady=5)


# Task List
list_frame = tk.Frame(
    root,
    bg=PINK,
    padx=10,
    pady=10
)
list_frame.pack(pady=18)

task_list = tk.Listbox(
    list_frame,
    font=("Arial", 12),
    bg=BOX_PINK,
    fg=BLACK,
    selectbackground=DARK_PINK,
    selectforeground=BLACK,
    relief="flat",
    width=42,
    height=10,
    activestyle="none",
    highlightthickness=0
)
task_list.pack()


# Action Buttons
button_frame = tk.Frame(root, bg=BG)
button_frame.pack(pady=5)

make_button(
    button_frame, "Mark as Done", GREEN,
    mark_done, 13
).grid(row=0, column=0, padx=5)

make_button(
    button_frame, "Delete Task", RED,
    delete_task, 13
).grid(row=0, column=1, padx=5)

make_button(
    button_frame, "Clear Done", LIGHT_PINK,
    clear_completed, 13
).grid(row=0, column=2, padx=5)


# Clear All Button
make_button(
    root, "CLEAR ALL TASKS", DARK_PINK,
    clear_all, 23
).pack(pady=12)


# Statistics
stats_frame = tk.Frame(root, bg=BG)
stats_frame.pack(pady=8)

total_label = tk.Label(
    stats_frame,
    text="Total Tasks: 0",
    font=("Arial", 11, "bold"),
    fg=BLACK,
    bg=BG
)
total_label.grid(row=0, column=0, padx=20)

completed_label = tk.Label(
    stats_frame,
    text="Completed: 0",
    font=("Arial", 11, "bold"),
    fg="#286B3D",
    bg=BG
)
completed_label.grid(row=0, column=1, padx=20)


# Footer
footer = tk.Label(
    root,
    text="Stay Focused  |  Stay Productive",
    font=("Arial", 9),
    fg="#634451",
    bg=BG
)
footer.pack(side="bottom", pady=12)


# Display saved tasks
update_list()

task_entry.focus()

root.mainloop()
