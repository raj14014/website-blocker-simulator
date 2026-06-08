import tkinter as tk
from tkinter import messagebox

from models.website import (
    add_website,
    get_websites,
    delete_website
)

from services.scheduler import (
    start_scheduler,
    stop_scheduler
)

from services.logger import add_log


class Dashboard:

    def __init__(self, root):

        self.root = root

        self.root.title(
            "Website Blocker Simulator"
        )

        self.root.geometry(
            "700x500"
        )

        self.website_entry = tk.Entry(
            root,
            width=40
        )

        self.website_entry.pack(
            pady=10
        )

        tk.Button(
            root,
            text="Add Website",
            command=self.add_site
        ).pack()

        self.listbox = tk.Listbox(
            root,
            width=60,
            height=15
        )

        self.listbox.pack(
            pady=20
        )

        tk.Button(
            root,
            text="Delete Website",
            command=self.delete_site
        ).pack()

        tk.Button(
            root,
            text="Start Simulation",
            command=self.start_blocking
        ).pack(
            pady=10
        )

        tk.Button(
            root,
            text="Stop Simulation",
            command=self.stop_blocking
        ).pack()

        self.load_data()

    def add_site(self):

        site = self.website_entry.get()

        if site:

            add_website(site)

            add_log(
                f"Added {site}"
            )

            self.load_data()

            self.website_entry.delete(
                0,
                tk.END
            )

    def load_data(self):

        self.listbox.delete(
            0,
            tk.END
        )

        websites = get_websites()

        for row in websites:

            self.listbox.insert(
                tk.END,
                f"{row[0]} - {row[1]}"
            )

    def delete_site(self):

        selected = (
            self.listbox.curselection()
        )

        if not selected:
            return

        item = self.listbox.get(
            selected[0]
        )

        id = int(
            item.split("-")[0].strip()
        )

        delete_website(id)

        add_log(
            f"Deleted website {id}"
        )

        self.load_data()

    def start_blocking(self):

        start_scheduler()

        messagebox.showinfo(
            "Status",
            "Simulation Started"
        )

    def stop_blocking(self):

        stop_scheduler()

        messagebox.showinfo(
            "Status",
            "Simulation Stopped"
        )