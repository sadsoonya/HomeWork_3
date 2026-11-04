import tkinter as tk
from tkinter import messagebox
import random
import os


class DiceGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Игровой кубик")
        self.root.geometry("450x500")
        self.root.resizable(False, False)
        self.root.configure(bg="#202938")

        self.current_number = 1

        self.create_interface()

    def create_interface(self):
        title = tk.Label(
            self.root,
            text="ИГРОВОЙ КУБИК",
            font=("Arial", 24, "bold"),
            bg="#202938",
            fg="white"
        )
        title.pack(pady=25)

        self.dice_canvas = tk.Canvas(
            self.root,
            width=200,
            height=200,
            bg="#202938",
            highlightthickness=0
        )
        self.dice_canvas.pack(pady=20)

        self.draw_dice(1)

        self.result_label = tk.Label(
            self.root,
            text="Выпало: 1",
            font=("Arial", 20, "bold"),
            bg="#202938",
            fg="#55d6be"
        )
        self.result_label.pack(pady=15)

        roll_button = tk.Button(
            self.root,
            text="БРОСИТЬ КУБИК",
            font=("Arial", 14, "bold"),
            bg="#55d6be",
            fg="#202938",
            activebackground="#38b49f",
            width=20,
            height=2,
            command=self.roll_dice
        )
        roll_button.pack(pady=20)

        exit_button = tk.Button(
            self.root,
            text="ВЫХОД",
            font=("Arial", 11),
            bg="#e76f51",
            fg="white",
            width=12,
            command=self.root.destroy
        )
        exit_button.pack(pady=5)

    def draw_dice(self, number):
        self.dice_canvas.delete("all")

        self.dice_canvas.create_rectangle(
            20, 20, 180, 180,
            fill="white",
            outline="#55d6be",
            width=5,
            stipple=""
        )

        positions = {
            1: [(100, 100)],
            2: [(60, 60), (140, 140)],
            3: [(60, 60), (100, 100), (140, 140)],
            4: [(60, 60), (140, 60), (60, 140), (140, 140)],
            5: [(60, 60), (140, 60), (100, 100),
                (60, 140), (140, 140)],
            6: [(60, 55), (140, 55), (60, 100),
                (140, 100), (60, 145), (140, 145)]
        }

        for x, y in positions[number]:
            self.dice_canvas.create_oval(
                x - 10, y - 10,
                x + 10, y + 10,
                fill="#202938",
                outline="#202938"
            )

    def roll_dice(self):
        self.current_number = random.randint(1, 6)

        self.draw_dice(self.current_number)

        self.result_label.config(
            text=f"Выпало: {self.current_number}"
        )


if __name__ == "__main__":
    root = tk.Tk()
    game = DiceGame(root)
    root.mainloop()