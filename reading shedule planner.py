import tkinter as tk
from tkinter import messagebox


def open_planner():
    win = tk.Toplevel(root)
    win.title("Schedule Calculator")

    tk.Label(win, text="Total pages:").pack()
    total_entry = tk.Entry(win)
    total_entry.pack()

    tk.Label(win, text="Pages per day:").pack()
    daily_entry = tk.Entry(win)
    daily_entry.pack()

    result = tk.Label(win, text="")
    result.pack(pady=10)

    def calculate():
        try:
            total = int(total_entry.get())
            daily = int(daily_entry.get())
            if total <= 0 or daily <= 0:
                raise ValueError
            result.config(
                text=f"Complete Days: {total // daily}\nRemaining Pages: {total % daily}"
            )
        except ValueError:
            messagebox.showerror(
                "Error", "Enter positive whole numbers.", parent=win
            )

    tk.Button(win, text="Calculate", command=calculate).pack(pady=5)


root = tk.Tk()
root.title("Reading Schedule Planner")
root.geometry("250x100")

tk.Button(root, text="Open Planner", command=open_planner).pack(pady=30)

root.mainloop()
