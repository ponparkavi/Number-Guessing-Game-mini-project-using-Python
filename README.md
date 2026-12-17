# 🔢 Number Guessing Game using Python

A simple and interactive Number Guessing Game developed using Python. The computer randomly generates a number between 1 and 100, and the player tries to guess the correct number within a limited number of attempts using helpful hints.

## ✨ Features

- 🎲 Random number generation between 1 and 100.
- 🎯 Limited attempts to guess the correct number.
- 💡 Hints when the guessed number is too high or too low.
- 🔍 Additional hints based on how close the guess is to the target.
- 🏆 Score calculation based on the number of attempts.
- ⚠️ Input validation to handle invalid entries.
- 🚪 Exit option to quit the game.
- 🔄 Replay option to play multiple rounds.

## 🛠️ Technologies Used

- Python 3
- Random Module
- Functions
- Conditional Statements
- While Loop
- Exception Handling
- User Input Handling

## 🎮 How to Play

1. Run the Python program.
2. The computer randomly generates a number between 1 and 100.
3. Enter your guessed number.
4. You have 7 attempts to find the correct number.
5. Follow the hints displayed:
   - **Too High:** Your guess is greater than the target number.
   - **Too Low:** Your guess is smaller than the target number.
   - **Very Close:** Your guess is within 5 numbers of the target.
   - **Getting Closer:** Your guess is within 15 numbers of the target.
6. Guess correctly to win and earn points.
7. Enter `0` to exit the current game.
8. Choose whether to play again.

## 💻 Installation and Execution

### 1. Clone the Repository

```bash
git clone https://github.com/ponparkavi/Number-Guessing-Game-mini-project-using-Python.git
```

### 2. Navigate to the Project Directory

```bash
cd Number-Guessing-Game-mini-project-using-Python
```

### 3. Run the Python Program

```bash
python number_guessing_game.py
```

## 📸 Sample Output

```text
===== NUMBER GUESSING GAME =====
Guess a number between 1 and 100
You have 7 attempts!

Enter your guess: 50
Too Low!
Hint: You are getting closer!
Remaining attempts: 6

Enter your guess: 75
Too High!
Remaining attempts: 5

Enter your guess: 65
Congratulations! You guessed correctly!
Total attempts: 3
Score: 50

Do you want to play again? (yes/no): no
Thanks for playing!
```

## 📚 Concepts Practiced

| Python Concept | Usage |
|---|---|
| Random Module | Generate random numbers |
| Functions | Organize reusable code |
| While Loop | Repeat gameplay |
| If-Else Statements | Compare guesses |
| Try-Except | Handle invalid input |
| Lists (Future Enhancement) | Store previous guesses |
| Arithmetic Operations | Calculate scores |

## 🚀 Future Enhancements

- Add difficulty levels (Easy, Medium, Hard).
- Prevent users from repeating previous guesses.
- Store high scores in a file.
- Display player statistics and game history.
- Add a graphical user interface using Tkinter.
- Implement a leaderboard using SQLite.

## 👩‍💻 Author

**Ponparkavi Veluchamy**

GitHub: https://github.com/ponparkavi

---

⭐ If you find this project interesting, don't forget to give it a star!
