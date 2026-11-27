# Magic 8ball in Python

**Magic 8ball** is a command-line application written in Python, inspired by the famous fortune-telling toy. It recreates the original concept by allowing users to ask questions and receive randomly selected answers through an interactive terminal interface.

The application features a dedicated main menu, an interactive question system and a credits section, all presented through a custom ASCII interface.

This project is part of my personal development projects, built to practise Python programming and experiment with application structure, terminal interaction and the Python standard library.

---

## Features

- **Interactive menu:** Navigate through the different sections of the application using a simple numbered menu.
- **Random answers:** Receive one of several predefined responses whenever you ask a question.
- **Multiple questions:** Continue asking questions without restarting the application.
- **Input validation:** Empty questions are rejected to prevent invalid interactions.
- **Thinking animation:** A short waiting period is displayed before revealing the answer.
- **Credits section:** Display information about the project, its developer and its current version.
- **Custom terminal interface:** An ASCII banner and formatted menus provide a consistent visual identity.

## Preview

The application runs directly in the terminal and features a custom interface displaying the Magic 8ball logo, version information and navigation options.

## Getting Started

### Requirements

- Python 3.x
- Windows operating system

The application uses Python's standard library and does not require additional package installations.

### Installation

Clone the repository:

```bash
git clone https://github.com/sayohelloworld/Magic_8ball_Python.git
```

Navigate to the project directory:

```bash
cd Magic_8ball_Python
```

### Launching the application

Start the application by executing the following command:

```bash
python 8ball.py
```

The application will open its main menu, allowing you to navigate through its available features.

## Project Structure

The project is organized into a main launcher and a separate source directory containing the application logic.

```text
Magic_8ball_Python/
│
├── 8ball.py
│
├── src/
│   └── main.py
│
└── README.md
```

**`8ball.py`** — Main entry point responsible for launching the application.

**`src/main.py`** — Contains the application logic, including the interactive menu, question handling, random answer selection and credits.

## Technologies

The project relies entirely on Python's built-in modules:

- **Python** — Main programming language.
- **`random`** — Selects a random answer from the predefined response list.
- **`os`** — Handles terminal screen clearing.
- **`sys`** — Manages application termination.
- **`time`** — Introduces a delay before displaying the generated answer.

## Version

**Current version:** `1.0.0`

## Author

Developed by **Sayo**.

GitHub: [@sayohelloworld](https://github.com/sayohelloworld)