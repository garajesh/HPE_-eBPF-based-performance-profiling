import pyroscope
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
import threading
import time

# ----------------------------------------------------
# PYROSCOPE CONFIGURATION
# ----------------------------------------------------
pyroscope.configure(
    application_name="python-task-manager",
    server_address="http://localhost:4040",
    tags={
        "env": "dev",
        "version": "1.0",
        "type": "desktop-ui"
    }
)

# ----------------------------------------------------
# TASK MANAGER APPLICATION
# ----------------------------------------------------
class TaskManager:

    def __init__(self, root):
        self.root = root

        self.root.title("Task Manager Pro")
        self.root.geometry("1000x650")
        self.root.configure(bg="#0f172a")

        self.build_ui()

        self.start_background_monitor()

    # ------------------------------------------------
    # UI DESIGN
    # ------------------------------------------------
    def build_ui(self):

        title = tk.Label(
            self.root,
            text="🗂 Task Manager Pro",
            font=("Segoe UI", 24, "bold"),
            bg="#0f172a",
            fg="white"
        )

        title.pack(pady=15)

        # INPUT SECTION
        top = tk.Frame(self.root, bg="#0f172a")
        top.pack(fill="x", padx=20)

        self.task_var = tk.StringVar()

        self.priority_var = tk.StringVar(value="Medium")

        task_entry = tk.Entry(
            top,
            textvariable=self.task_var,
            font=("Segoe UI", 12),
            width=45
        )

        task_entry.grid(row=0, column=0, padx=8)

        priority = ttk.Combobox(
            top,
            textvariable=self.priority_var,
            values=["High", "Medium", "Low"],
            width=12,
            state="readonly"
        )

        priority.grid(row=0, column=1, padx=8)

        tk.Button(
            top,
            text="Add Task",
            command=self.add_task,
            bg="#22c55e",
            fg="white",
            font=("Segoe UI", 11, "bold"),
            width=12
        ).grid(row=0, column=2, padx=6)

        tk.Button(
            top,
            text="Delete",
            command=self.delete_task,
            bg="#ef4444",
            fg="white",
            font=("Segoe UI", 11, "bold"),
            width=12
        ).grid(row=0, column=3, padx=6)

        tk.Button(
            top,
            text="Complete",
            command=self.complete_task,
            bg="#3b82f6",
            fg="white",
            font=("Segoe UI", 11, "bold"),
            width=12
        ).grid(row=0, column=4, padx=6)

        # STATS
        self.stats = tk.Label(
            self.root,
            text="",
            font=("Segoe UI", 11),
            bg="#0f172a",
            fg="#cbd5e1"
        )

        self.stats.pack(anchor="w", padx=25, pady=10)

        # TABLE
        columns = ("Task", "Priority", "Status", "Created")

        self.tree = ttk.Treeview(
            self.root,
            columns=columns,
            show="headings",
            height=20
        )

        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=180)

        self.tree.column("Task", width=400)

        self.tree.pack(fill="both", expand=True, padx=20, pady=10)

        # STYLE
        style = ttk.Style()

        style.theme_use("clam")

        style.configure(
            "Treeview",
            rowheight=30,
            font=("Segoe UI", 10),
            background="white"
        )

        style.configure(
            "Treeview.Heading",
            font=("Segoe UI", 11, "bold")
        )

        self.refresh_stats()

    # ------------------------------------------------
    # ADD TASK
    # ------------------------------------------------
    def add_task(self):

        task = self.task_var.get().strip()

        if not task:
            messagebox.showwarning("Warning", "Please enter task")
            return

        # CPU LOAD FOR PYROSCOPE
        total = 0

        for i in range(200000):
            total += i * i

        created = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        row = (
            task,
            self.priority_var.get(),
            "Pending",
            created
        )

        self.tree.insert("", "end", values=row)

        self.task_var.set("")

        self.refresh_stats()

    # ------------------------------------------------
    # DELETE TASK
    # ------------------------------------------------
    def delete_task(self):

        selected = self.tree.selection()

        if not selected:
            return

        for item in selected:
            self.tree.delete(item)

        self.refresh_stats()

    # ------------------------------------------------
    # COMPLETE TASK
    # ------------------------------------------------
    def complete_task(self):

        selected = self.tree.selection()

        for item in selected:

            values = list(self.tree.item(item, "values"))

            values[2] = "Completed"

            self.tree.item(item, values=values)

        self.refresh_stats()

    # ------------------------------------------------
    # REFRESH STATS
    # ------------------------------------------------
    def refresh_stats(self):

        total = len(self.tree.get_children())

        completed = 0

        for item in self.tree.get_children():

            vals = self.tree.item(item, "values")

            if vals[2] == "Completed":
                completed += 1

        pending = total - completed

        self.stats.config(
            text=f"Total: {total}   Completed: {completed}   Pending: {pending}"
        )

    # ------------------------------------------------
    # BACKGROUND THREAD
    # ------------------------------------------------
    def start_background_monitor(self):

        def worker():

            while True:
                time.sleep(5)

        threading.Thread(
            target=worker,
            daemon=True
        ).start()


# ----------------------------------------------------
# RUN APPLICATION
# ----------------------------------------------------
if __name__ == "__main__":

    root = tk.Tk()

    app = TaskManager(root)

    root.mainloop()
