# Crusher Game (A Tkinter Candy Crush Clone)

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

A vibrant and fully-functional clone of the popular match-three game, Candy Crush, built entirely in Python using the standard `tkinter` library. This project is a demonstration of creating a dynamic, animated game without the need for any external image assets, using only procedural graphics.

## ✨ Features

-   **Responsive & Resizable Game Board**: The game window can be resized, and the board will adjust accordingly.
-   **Procedural Candy Graphics**: No image files needed! All candies are drawn using `tkinter.Canvas` shapes.
-   **Click-and-Swap Mechanics**: Simple and intuitive controls for swapping adjacent candies.
-   **Smooth Animations**: Fluid animations for swapping, matching, and falling candies.
-   **Match Detection**: Automatically detects and clears matches of 3, 4, or 5 candies in a row or column.
-   **Cascading Combos**: Matches trigger new candies to fall, potentially creating awesome chain reactions.
-   **Scoring System & Move Counter**: Keep track of your score and race against the limited number of moves.
-   **Game Over & Restart**: A clear game-over condition and a simple restart button to play again.

## 🛠️ Technology Stack

-   **Language**: Python 3
-   **GUI Library**: `tkinter` (Python's standard GUI library)

## 🚀 Getting Started

To get a local copy up and running, follow these simple steps.

### Prerequisites

You need to have Python 3 installed on your system. `tkinter` is included in most standard Python installations, so no additional libraries are required.

### How to Run

1.  **Clone the repository:**
    ```sh
    git clone https://github.com/azario0/crusher_game.git
    ```
2.  **Navigate to the project directory:**
    ```sh
    cd crusher_game
    ```
3.  **Run the Python script:**
    ```sh
    python app.py
    ```
    *(Assuming your main file is named `app.py`. If not, replace it with the correct filename.)*

## 🎮 How to Play

1.  Click on a candy to select it (it will be highlighted).
2.  Click on an adjacent candy (up, down, left, or right) to swap them.
3.  If the swap creates a line of 3 or more identical candies, they will be cleared, and you will earn points.
4.  You have a limited number of moves. Try to get the highest score before you run out!

## 📜 License

This project is licensed under the MIT License. See the `LICENSE` file for more details.

---

_Project created by [azario0](https://github.com/azario0)._
```