# import tkinter as tk

# from database.db import create_tables

# from ui.login import Login

# from ui.dashboard import Dashboard

# create_tables()

# root = tk.Tk()

# def open_dashboard():

#     for widget in root.winfo_children():
#         widget.destroy()

#     Dashboard(root)

# Login(
#     root,
#     open_dashboard
# )

# root.mainloop()


import tkinter as tk

print("Program Started")

root = tk.Tk()

root.title("Website Blocker Test")
root.geometry("400x300")

label = tk.Label(
    root,
    text="Tkinter is Working!",
    font=("Arial", 18)
)

label.pack(pady=50)

root.mainloop()