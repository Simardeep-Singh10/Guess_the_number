import tkinter as tk
from tkinter import messagebox
import random
import os

class NumberGuessingGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Number Guessing Game")
        self.root.geometry("400x400")

        self.players_data = {}
        self.best_player = ""
        self.min_attempts = float('inf')

        self.create_start_screen()

    def create_start_screen(self):
        self.clear_window()

        self.title_label = tk.Label(self.root, text="Number Guessing Game", font=("Helvetica", 16))
        self.title_label.pack(pady=10)

        self.name_label = tk.Label(self.root, text="Enter Player Name:")
        self.name_label.pack()
        self.name_entry = tk.Entry(self.root)
        self.name_entry.pack(pady=5)

        self.difficulty_label = tk.Label(self.root, text="Choose Difficulty Level:")
        self.difficulty_label.pack()
        self.difficulty_var = tk.StringVar()
        self.difficulty_var.set("easy")

        self.easy_radio = tk.Radiobutton(self.root, text="Easy (10 Attempts)", variable=self.difficulty_var, value="easy")
        self.easy_radio.pack()
        self.hard_radio = tk.Radiobutton(self.root, text="Hard (5 Attempts)", variable=self.difficulty_var, value="hard")
        self.hard_radio.pack()

        self.start_button = tk.Button(self.root, text="Start Game", command=self.start_game)
        self.start_button.pack(pady=20)

    def start_game(self):
        self.player_name = self.name_entry.get().strip()
        if not self.player_name:
            messagebox.showerror("Error", "Please enter a player name.")
            return

        self.difficulty = self.difficulty_var.get()
        self.attempts_left = 10 if self.difficulty == "easy" else 5
        self.secret_number = random.randint(1, 100)
        self.attempts_used = 0

        self.create_game_screen()

    def create_game_screen(self):
        self.clear_window()

        self.info_label = tk.Label(self.root, text=f"I'm thinking of a number between 1 and 100\nAttempts Left: {self.attempts_left}")
        self.info_label.pack(pady=10)

        self.guess_entry = tk.Entry(self.root)
        self.guess_entry.pack()

        self.submit_button = tk.Button(self.root, text="Submit Guess", command=self.check_guess)
        self.submit_button.pack(pady=10)

    def check_guess(self):
        try:
            guess = int(self.guess_entry.get())
        except ValueError:
            messagebox.showwarning("Invalid Input", "Please enter a valid number.")
            return

        self.attempts_used += 1
        self.attempts_left -= 1

        if guess == self.secret_number:
            messagebox.showinfo("Correct!", f"Congratulations {self.player_name}, you guessed the number in {self.attempts_used} attempts!")
            self.players_data[self.player_name] = self.attempts_used
            self.update_best_player()
            self.ask_another_player()
        elif self.attempts_left == 0:
            messagebox.showinfo("Game Over", f"Out of attempts! The number was {self.secret_number}.")
            self.players_data[self.player_name] = "Not Guessed"
            self.ask_another_player()
        else:
            feedback = "Too high!" if guess > self.secret_number else "Too low!"
            self.info_label.config(text=f"{feedback}\nAttempts Left: {self.attempts_left}")
            self.guess_entry.delete(0, tk.END)

    def ask_another_player(self):
        if messagebox.askyesno("Next Player", "Is there another player?"):
            self.create_start_screen()
        else:
            self.show_results()

    def show_results(self):
        self.clear_window()

        result_label = tk.Label(self.root, text="Game Results", font=("Helvetica", 14))
        result_label.pack(pady=10)

        for name, attempts in self.players_data.items():
            tk.Label(self.root, text=f"{name}: {attempts}").pack()

        if self.best_player:
            tk.Label(self.root, text=f"\nBest Player: {self.best_player} ({self.min_attempts} attempts)", font=("Helvetica", 12, "bold")).pack(pady=10)
            os.makedirs("files", exist_ok=True)
            with open("files/text.txt", 'w') as file:
                file.write(f"Player {self.best_player} finished in {self.min_attempts} attempt(s)\n")

        tk.Button(self.root, text="Play Again", command=self.create_start_screen).pack(pady=5)
        tk.Button(self.root, text="Exit", command=self.root.quit).pack(pady=5)

    def update_best_player(self):
        if isinstance(self.players_data[self.player_name], int) and self.players_data[self.player_name] < self.min_attempts:
            self.min_attempts = self.players_data[self.player_name]
            self.best_player = self.player_name

    def clear_window(self):
        for widget in self.root.winfo_children():
            widget.destroy()

if __name__ == '__main__':
    root = tk.Tk()
    app = NumberGuessingGame(root)
    root.mainloop()
