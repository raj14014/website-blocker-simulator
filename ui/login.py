import tkinter as tk
from tkinter import messagebox

class Login:

    def __init__(
        self,
        root,
        success_callback
    ):

        self.root = root

        self.success_callback = (
            success_callback
        )

        tk.Label(
            root,
            text="Username"
        ).pack()

        self.username = tk.Entry(
            root
        )

        self.username.pack()

        tk.Label(
            root,
            text="Password"
        ).pack()

        self.password = tk.Entry(
            root,
            show="*"
        )

        self.password.pack()

        tk.Button(
            root,
            text="Login",
            command=self.login
        ).pack(
            pady=10
        )

    def login(self):

        if (
            self.username.get() == "admin"
            and
            self.password.get() == "admin"
        ):

            self.success_callback()

        else:

            messagebox.showerror(
                "Error",
                "Invalid Login"
            )