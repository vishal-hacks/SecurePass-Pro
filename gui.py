import tkinter as tk

from tkinter import ttk, messagebox
from datetime import datetime

from config import (
    APP_NAME,
    APP_VERSION,
    DEVELOPER,
    COMPANY,
    DEFAULT_LENGTH,
    MIN_LENGTH,
    MAX_LENGTH
)

from password_generator import generate_multiple_passwords
from password_strength import check_strength


class SecurePassApp:

    def __init__(self, root):

        self.root = root

        self.root.title(f"{APP_NAME} v{APP_VERSION}")
        self.root.geometry("850x620")
        self.root.minsize(650, 550)

        self.dark_mode = True
        self.passwords = []
        self.history = []

        self.length_var = tk.IntVar(value=DEFAULT_LENGTH)
        self.count_var = tk.IntVar(value=1)

        self.uppercase_var = tk.BooleanVar(value=True)
        self.lowercase_var = tk.BooleanVar(value=True)
        self.numbers_var = tk.BooleanVar(value=True)
        self.symbols_var = tk.BooleanVar(value=True)

        self.hide_var = tk.BooleanVar(value=False)

        self.create_widgets()
        self.apply_theme()


    # Create application interface

    def create_widgets(self):

        self.container = tk.Frame(self.root)
        self.container.pack(
            fill="both", expand=True, padx=20, pady=10
    )

        # Application header

        self.title_label = tk.Label(
            self.container,
            text="SECUREPASS PRO",
            font=("Segoe UI", 27, "bold")
        )
        self.title_label.pack(pady=(5, 0))

        self.subtitle_label = tk.Label(
            self.container,
            text="Secure & Customizable Password Generator",
            font=("Segoe UI", 11)
        )
        self.subtitle_label.pack(pady=(0, 15))

        self.theme_button = ttk.Button(
            self.container,
            text="Switch Theme",
            command=self.toggle_theme
        )
        self.theme_button.pack(pady=5)

        # Generated passwords

        self.output_frame = tk.Frame(self.container)
        self.output_frame.pack(fill="both", expand=True, pady=10)

        self.password_list = tk.Listbox(
            self.output_frame,
            font=("Consolas", 14),
            height=3,
            selectmode=tk.SINGLE,
            exportselection=False,
            relief="flat",
            borderwidth=0
        )

        scrollbar = ttk.Scrollbar(
            self.output_frame,
            orient="vertical",
            command=self.password_list.yview
        )

        self.password_list.config(
            yscrollcommand=scrollbar.set
        )

        self.password_list.pack(
            side="left", fill="both", expand=True
        )

        scrollbar.pack(side="right", fill="y")

        self.password_list.bind(
            "<<ListboxSelect>>",
            self.update_strength
        )

        # Password strength

        self.strength_label = tk.Label(
            self.container,
            text="Password Strength: Not Generated",
            font=("Segoe UI", 12, "bold")
        )
        self.strength_label.pack(pady=5)

        self.strength_bar = ttk.Progressbar(
            self.container,
            maximum=100,
            mode="determinate"
        )
        self.strength_bar.pack(fill="x", pady=5)

        # Password settings

        self.settings_frame = tk.Frame(self.container)
        self.settings_frame.pack(fill="x", pady=10)

        tk.Label(
            self.settings_frame,
            text="Password Length",
            font=("Segoe UI", 12, "bold")
        ).grid(row=0, column=0, sticky="w", pady=5)

        self.length_spinbox = ttk.Spinbox(
            self.settings_frame,
            from_=MIN_LENGTH,
            to=MAX_LENGTH,
            textvariable=self.length_var,
            width=10
        )
        self.length_spinbox.grid(
            row=0, column=1, padx=15, pady=5
        )

        tk.Label(
            self.settings_frame,
            text="Number of Passwords",
            font=("Segoe UI", 12, "bold")
        ).grid(row=1, column=0, sticky="w", pady=5)

        self.count_spinbox = ttk.Spinbox(
            self.settings_frame,
            from_=1,
            to=20,
            textvariable=self.count_var,
            width=10
        )
        self.count_spinbox.grid(
            row=1, column=1, padx=15, pady=5
        )

        # Character selection

        self.options_frame = tk.Frame(self.container)
        self.options_frame.pack(fill="x", pady=5)

        options = [
            ("Uppercase Letters (A-Z)", self.uppercase_var),
            ("Lowercase Letters (a-z)", self.lowercase_var),
            ("Numbers (0-9)", self.numbers_var),
            ("Special Symbols (!@#$)", self.symbols_var)
        ]

        self.options_frame.columnconfigure(0, weight=1)
        self.options_frame.columnconfigure(1, weight=1)

        for index, (text, variable) in enumerate(options):

            ttk.Checkbutton(
                self.options_frame,
                text=text,
                variable=variable
            ).grid(
                row=index // 2,
                column=index % 2,
                sticky="w",
                padx=5,
                pady=4
           )

        ttk.Checkbutton(
           self.options_frame,
           text="Hide Passwords",
           variable=self.hide_var,
           command=self.display_passwords
        ).grid(
            row=2,
            column=0,
            columnspan=2,
            sticky="w",
            padx=5,
            pady=4
       )

        # Application buttons

        self.button_frame = tk.Frame(self.container)
        self.button_frame.pack(fill="x", pady=10)

        buttons = [
            ("Generate", self.generate),
            ("Copy", self.copy_password),
            ("Clear", self.clear_passwords),
            ("History", self.show_history)
        ]

        for column, (text, command) in enumerate(buttons):

            self.button_frame.columnconfigure(
                column, weight=1
            )

            ttk.Button(
                self.button_frame,
                text=text,
                command=command
            ).grid(
                row=0,
                column=column,
                padx=4,
                sticky="ew",
                ipady=7
            )

        # Status message

        self.status_label = tk.Label(
            self.container,
            text="Ready to generate passwords.",
            font=("Segoe UI", 10)
        )
        self.status_label.pack(pady=5)

        # Footer

        self.footer_label = tk.Label(
            self.container,
            text=(
                f"Developed by: {DEVELOPER}\n"
                f"{COMPANY} | Python Developer Internship"
            ),
            font=("Segoe UI", 10)
        )
        self.footer_label.pack(pady=5)


    # Generate passwords

    def generate(self):

        try:

            length = self.length_var.get()
            count = self.count_var.get()

            self.passwords = generate_multiple_passwords(
                count=count,
                length=length,
                uppercase=self.uppercase_var.get(),
                lowercase=self.lowercase_var.get(),
                numbers=self.numbers_var.get(),
                symbols=self.symbols_var.get()
            )

            self.display_passwords()

            # Save session activity, not actual passwords

            self.history.append({
                "time": datetime.now().strftime("%H:%M:%S"),
                "count": count,
                "length": length
            })

            self.status_label.config(
                text=f"{count} password(s) generated successfully."
            )

        except (ValueError, tk.TclError) as error:

            messagebox.showerror(
                "Invalid Input",
                str(error)
            )


    # Display or hide passwords

    def display_passwords(self):

        self.password_list.delete(0, tk.END)

        for password in self.passwords:

            if self.hide_var.get():
                display = "●" * len(password)
            else:
                display = password

            self.password_list.insert(tk.END, display)

        if self.passwords:

            self.password_list.selection_set(0)
            self.update_strength()


    # Update password strength

    def update_strength(self, event=None):

        selection = self.password_list.curselection()

        if not selection:
            return

        password = self.passwords[selection[0]]

        strength, color = check_strength(password)

        self.strength_label.config(
            text=f"Password Strength: {strength}",
            fg=color
        )

        levels = {
            "Weak": 25,
            "Medium": 50,
            "Strong": 75,
            "Very Strong": 100
        }

        self.strength_bar["value"] = levels[strength]


    # Copy selected password

    def copy_password(self):

        selection = self.password_list.curselection()

        if not selection:

            messagebox.showwarning(
                "Warning",
                "Please generate and select a password first."
            )

            return

        password = self.passwords[selection[0]]

        self.root.clipboard_clear()
        self.root.clipboard_append(password)

        self.status_label.config(
            text="Password copied to clipboard."
        )


    # Clear passwords

    def clear_passwords(self):

        self.passwords.clear()

        self.password_list.delete(0, tk.END)

        self.strength_bar["value"] = 0

        self.strength_label.config(
            text="Password Strength: Not Generated",
            fg="#94a3b8" if self.dark_mode else "#334155"
        )

        self.status_label.config(
            text="Password list cleared."
        )


    # Show session history

    def show_history(self):

        if not self.history:

            messagebox.showinfo(
                "History",
                "No generation history available."
            )

            return

        entries = []

        for item in self.history[-20:]:

            entries.append(
                f"{item['time']} | "
                f"{item['count']} password(s) | "
                f"Length: {item['length']}"
            )

        messagebox.showinfo(
            "Session History",
            "\n".join(entries)
        )


    # Change theme

    def toggle_theme(self):

        self.dark_mode = not self.dark_mode

        self.apply_theme()


    # Apply dark or light theme

    def apply_theme(self):

        if self.dark_mode:

            background = "#0f172a"
            foreground = "#f8fafc"
            input_bg = "#1e293b"

        else:

            background = "#f1f5f9"
            foreground = "#0f172a"
            input_bg = "#ffffff"

        self.root.config(bg=background)

        def update_colors(widget):

            if isinstance(widget, tk.Frame):
                widget.configure(bg=background)

            elif isinstance(widget, tk.Label):
                widget.configure(
                    bg=background,
                    fg=foreground
                )

            for child in widget.winfo_children():
                update_colors(child)

        update_colors(self.root)

        self.title_label.config(fg="#3b82f6")

        self.password_list.config(
            bg=input_bg,
            fg=foreground,
            selectbackground="#2563eb",
            selectforeground="#ffffff"
        )

        style = ttk.Style()

        style.theme_use("clam")

        style.configure(
            "TCheckbutton",
            background=background,
            foreground=foreground,
            font=("Segoe UI", 11)
        )

        style.map(
            "TCheckbutton",
            background=[("active", background)]
        )

        style.configure(
            "TButton",
            background="#2563eb",
            foreground="#ffffff",
            font=("Segoe UI", 10, "bold"),
            padding=7
        )

        style.map(
            "TButton",
            background=[("active", "#1d4ed8")]
        )

        style.configure(
            "Horizontal.TProgressbar",
            background="#22c55e"
        )

        if self.passwords:
            self.update_strength()