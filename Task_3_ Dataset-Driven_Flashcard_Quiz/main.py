
import csv
import random
import ast

file_name = "simple_qa.csv"

questions = []

with open(file_name, "r", encoding="utf-8", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
     if row["problem"].strip() and row["answer"].strip():
        row["metadata"] = ast.literal_eval(row["metadata"])
        questions.append(row)

print("Total valid questions:", len(questions))
topics = set()

for question in questions:
    topic = question["metadata"].get("topic")

    if topic:
        topics.add(topic)

print("\nAvailable topics:")

for topic in sorted(topics):
    print("-", topic)
    
while True:
    selected_topic = input("\nChoose a topic: ").strip()

    matched_topic = next(
        (topic for topic in topics if topic.lower() == selected_topic.lower()),
        None
    )

    if matched_topic:
        selected_topic = matched_topic
        break
    else:
        print("Invalid topic. Please choose from the available topics.")
        
filtered_questions = []

for question in questions:
    if question["metadata"].get("topic") == selected_topic:
        filtered_questions.append(question)

print("\nQuestions available in", selected_topic, ":", len(filtered_questions))

random.shuffle(filtered_questions)

while True:
    try:
        count = int(input("How many questions do you want? "))

        if 1 <= count <= len(filtered_questions):
            break
        else:
            print(f"Please enter a number between 1 and {len(filtered_questions)}.")

    except ValueError:
        print("Invalid input. Please enter a number.")

selected_questions = filtered_questions[:count]

print("Quiz questions selected:", len(selected_questions))

score = 0
missed_questions = []

for index, question in enumerate(selected_questions, start=1):
    print(f"\nQuestion {index}:")
    print(question["problem"])

    input("\nPress Enter to reveal the answer...")

    print("Correct answer:", question["answer"])

    choice = input("Was your answer correct? (y/n): ").lower().strip()

    while choice not in ["y", "n"]:
        print("Invalid choice. Please enter y or n.")
        choice = input("Was your answer correct? (y/n): ").lower().strip()

    if choice == "y":
        score += 1
    else:
        missed_questions.append(question)

# Final results (outside the loop)
print("\n===== QUIZ RESULTS =====")
print("Total questions:", len(selected_questions))
print("Correct answers:", score)
print("Incorrect answers:", len(missed_questions))
print("Final score:", f"{score}/{len(selected_questions)}")

print("\n===== MISSED QUESTIONS =====")

for question in missed_questions:
    print("\nQuestion:", question["problem"])
    print("Correct answer:", question["answer"])
    
if missed_questions:
    retry = input("\nDo you want to retry missed questions? (y/n): ").lower().strip()

    if retry == "y":
        print("\n===== RETRY ROUND =====")

        retry_score = 0

        for index, question in enumerate(missed_questions, start=1):
            print(f"\nQuestion {index}:")
            print(question["problem"])

            input("\nPress Enter to reveal the answer...")

            print("Correct answer:", question["answer"])

            choice = input("Was your answer correct? (y/n): ").lower().strip()

            while choice not in ["y", "n"]:
                print("Invalid choice. Please enter y or n.")
                choice = input("Was your answer correct? (y/n): ").lower().strip()

            if choice == "y":
                retry_score += 1

        print("\nRetry score:", retry_score, "/", len(missed_questions))
