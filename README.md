# Project 4: General Knowledge Quiz

A beginner-friendly command-line General Knowledge Quiz built with Python.

## Goal
Ask the user three general knowledge questions, award one point for each correct answer, and display the final score.

## Features
- Asks three questions
- Awards +1 point for each correct answer
- Checks answers without case sensitivity
- Removes leading/trailing spaces from user input
- Displays the final score out of 3
- Shows a message based on the score

## Concepts Used
- Variables (`score`)
- Conditional statements (`if`, `elif`, `else`)
- Functions
- User input (`input()`)
- String methods (`strip()` and `lower()`)
- State management through a score counter

## Requirements
- Python 3.8 or later
- No external libraries required

## How to Run
Open a terminal in this folder and run:

```bash
python main.py
```

## Sample Questions
1. What is the capital of France? — Paris
2. Which planet is known as the Red Planet? — Mars
3. How many days are there in a week? — 7

Each correct answer adds one point. The final score is displayed out of 3.

## Note
This is a simple command-line quiz. Questions and answers are defined in `main.py`.
