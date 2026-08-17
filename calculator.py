import os
import tkinter as tk
from tkinter import messagebox
import winsound


class muraghotningacalculator(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("calculator sa murag HOT🔥")
        self.resizable(False, False)
        self.configure(bg="#202124", padx=14, pady=14)

        self.expression = tk.StringVar()

    
        default_audio = os.path.join(
            os.path.dirname(os.path.abspath(__file__)),
            "equals.music.wav.wav"
        )
        self.audio_file = default_audio if os.path.isfile(default_audio) else ""

        tk.Label(
            self, text="ah mura mag na sobraan sa ka hot🔥", font=("Segoe UI", 20, "bold"),
            fg="white", bg="#202124"
        ).grid(row=0, column=0, columnspan=4, sticky="w", pady=(0, 8))

        self.display = tk.Entry(
            self, textvariable=self.expression, justify="right",
            font=("Segoe UI", 22), width=18, bd=0, relief="flat",
            bg="#303134", fg="white", insertbackground="white"
        )
        self.display.grid(
            row=1, column=0, columnspan=4,
            sticky="ew", ipady=12, pady=(0, 10)
        )
        self.display.bind("<Return>", lambda _event: self.calculate())
        self.display.focus()

        keys = [
            ("C", self.clear, "#b3261e"),
            ("⌫", self.backspace, "#5f6368"),
            ("(", lambda: self.add("("), "#5f6368"),
            (")", lambda: self.add(")"), "#5f6368"),

            ("7", lambda: self.add("7"), "#3c4043"),
            ("8", lambda: self.add("8"), "#3c4043"),
            ("9", lambda: self.add("9"), "#3c4043"),
            ("÷", lambda: self.add("/"), "#5f6368"),

            ("4", lambda: self.add("4"), "#3c4043"),
            ("5", lambda: self.add("5"), "#3c4043"),
            ("6", lambda: self.add("6"), "#3c4043"),
            ("×", lambda: self.add("*"), "#5f6368"),

            ("1", lambda: self.add("1"), "#3c4043"),
            ("2", lambda: self.add("2"), "#3c4043"),
            ("3", lambda: self.add("3"), "#3c4043"),
            ("−", lambda: self.add("-"), "#5f6368"),

            ("0", lambda: self.add("0"), "#3c4043"),
            ("=", self.calculate, "#1a73e8"),
            ("+", lambda: self.add("+"), "#5f6368"),
        ]

        for index, (label, command, color) in enumerate(keys):
            row, column = divmod(index, 4)

            tk.Button(
                self, text=label, command=command,
                font=("Segoe UI", 15, "bold"),
                width=5, height=2, bd=0,
                bg=color, fg="white",
                activebackground=color,
                activeforeground="white"
            ).grid(row=row + 2, column=column, padx=3, pady=3, sticky="nsew")

    def add(self, value):
        self.expression.set(self.expression.get() + value)

    def clear(self):
        self.expression.set("")

    def backspace(self):
        self.expression.set(self.expression.get()[:-1])

    def calculate(self):
        expression = self.expression.get().strip()

        if not expression:
            return

        try:
            allowed = set("0123456789+-*/.() ")

            if not set(expression) <= allowed:
                raise ValueError

            result = eval(expression, {"__builtins__": {}}, {})
            self.expression.set(str(result))
            self.play_music()

        except ZeroDivisionError:
            messagebox.showerror("Calculator", "you cannot divide that hot by zero🔥🔥🔥.")
        except (SyntaxError, ValueError, TypeError):
            messagebox.showerror("Calculator", "please enter a valid hot calculation🔥🔥🔥🔥.")

    def play_music(self):
        if not self.audio_file:
            return

        try:
            winsound.PlaySound(
                self.audio_file,
                winsound.SND_FILENAME | winsound.SND_ASYNC
            )
        except RuntimeError:
            messagebox.showwarning(
                "Music",
                "Could not play equals_music.wav."
            )


if __name__ == "__main__":
    muraghotningacalculator().mainloop()