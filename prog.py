import tkinter as tk
from tkinter import ttk


def start_progress(progress, status_label, root):
    progress["value"] = 0
    status_label.config(text="Starting...")
    root.after(50, step_progress, progress, status_label, root, 0)


def step_progress(progress, status_label, root, value):
    if value > 100:
        status_label.config(text="Completed.")
        return

    progress["value"] = value
    status_label.config(text=f"{value}%")
    root.after(30, step_progress, progress, status_label, root, value + 1)


def main():
    root = tk.Tk()
    root.title("Progress Bar")
    root.geometry("360x140")
    root.resizable(False, False)

    title = tk.Label(root, text="Task Progress", font=("Segoe UI", 12, "bold"))
    title.pack(pady=(12, 6))

    progress = ttk.Progressbar(root, orient="horizontal", length=280, mode="determinate")
    progress.pack(pady=6)

    status_label = tk.Label(root, text="0%", font=("Segoe UI", 10))
    status_label.pack(pady=(4, 8))

    start_btn = tk.Button(
        root,
        text="Start",
        width=12,
        command=lambda: start_progress(progress, status_label, root),
    )
    start_btn.pack()

    root.mainloop()


if __name__ == "__main__":
    main()
