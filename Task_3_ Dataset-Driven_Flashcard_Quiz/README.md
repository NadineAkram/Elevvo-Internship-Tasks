
# Dataset-Driven Flashcard Quiz Application

## Project Description

A command-line flashcard quiz application built with Python.
It uses a public question-and-answer dataset to help users
practice and test their knowledge across different topics.

## Features

- Load questions from a CSV dataset.
- Skip incomplete questions.
- Select a topic for the quiz.
- Choose the number of questions.
- Display questions one at a time.
- Reveal the correct answer.
- Track the final score.
- Display missed questions and their correct answers.
- Retry incorrect questions.
- Validate user input.

## Technologies Used

- Python 3
- csv module
- random module
- ast module
- Hugging Face Dataset

## Project Structure

Task-03-Flashcard-Quiz/
│
├── main.py
├── simple_qa.csv
└── README.md

## How to Run

1. Download the dataset and place `simple_qa.csv` in the project folder.
2. Open the project folder in VS Code.
3. Run the following command in the terminal:

   python main.py

4. Choose a topic.
5. Enter the number of questions.
6. Answer the quiz and review your results.

## Dataset Credit

Dataset: SimpleQA

Source: https://huggingface.co/datasets/oidlabs/simpleQA

License: MIT

The dataset is used for educational and practice purposes.

## Author

Nadine Akram
