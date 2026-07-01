# 🎯 Number Guessing Game (Python)

A fun command-line Python game where the computer randomly selects a number between **1 and 100**, and the player has **10 attempts** to guess the correct number.

---

## 📌 Features

- Random number generation between **1 and 100**
- Maximum of **10 attempts** per game
- Hints after every guess:
  - 📉 Too Low
  - 📈 Too High
- Displays remaining attempts
- Input validation using `try-except`
- Option to play again after losing
- Console-based interactive game

---

## 🛠️ Technologies Used

- Python 3
- Random Module

---

## 📂 Project Structure

```
number_guessing_game.py
README.md
```

---

## ▶️ How to Run

1. Install Python 3.
2. Save the program as `number_guessing_game.py`.
3. Open Terminal or Command Prompt.
4. Run the program:

```bash
python number_guessing_game.py
```

---

## 🎮 How to Play

1. The computer randomly selects a number between **1 and 100**.
2. Enter your guess.
3. The game will tell you whether your guess is:
   - 📉 Too Low
   - 📈 Too High
4. Continue guessing until:
   - You guess the correct number, or
   - You use all **10 attempts**.
5. If you lose, the correct number is displayed and you can choose to play again.

---

## 💻 Sample Output

```
======== NUMBER GUESSING GAME ========

I have selected a number between 1 and 100.
You have to guess the number in 10 attempts.

Enter your guess number: 45
📉 Too Low!
Attempts left: 9

Enter your guess number: 72
📈 Too High!
Attempts left: 8

Enter your guess number: 60
👌👌👍 Congratulations! You guessed the number in 3 attempts.
```

---

## 📚 Python Concepts Used

- `while` loop
- Nested loops
- `if-elif-else`
- `break`
- Variables
- `input()`
- `int()`
- `try-except`
- `random.randint()`
- f-Strings
- String methods (`lower()`)

---

## 🔄 Program Flow

1. Start the game.
2. Generate a random number between **1 and 100**.
3. Allow the player up to **10 attempts**.
4. Compare the guessed number with the secret number.
5. Display hints (**Too High** or **Too Low**).
6. If the player guesses correctly, display a congratulatory message.
7. If all attempts are used, reveal the correct number.
8. Ask the player if they want to play again.
9. Exit the game if the player chooses **No**.

---

## 🚀 Future Improvements

- Add difficulty levels (Easy, Medium, Hard).
- Track the highest score.
- Save game history to a file.
- Add a timer for each guess.
- Display statistics such as wins, losses, and average attempts.
- Create a graphical user interface (GUI) using Tkinter.

---

## 👩‍💻 Author

**Pratiksha Pasarge**

Python Number Guessing Game Project
