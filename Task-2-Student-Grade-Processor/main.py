from grade_processor import (
    calculate_average,
    get_highest_score,
    get_lowest_score,
    get_status,
    validate_scores,
    InvalidScoreError
    
    
    
    
)

students = [
    {"name": "Ahmed", "scores": [80, 90, 70]},
    {"name": "Mona", "scores": [95, 85, 100]},
    {"name": "Ali", "scores": [40, 150, 30]},
    {"name": "Omar", "scores": []}
]

for student in students:
    name = student["name"]
    scores = student["scores"]

    try:
        validate_scores(scores)

        average = calculate_average(scores)
        highest = get_highest_score(scores)
        lowest = get_lowest_score(scores)
        status = get_status(average)

        print("\nStudent:", name)
        print("Average:", average)
        print("Highest:", highest)
        print("Lowest:", lowest)
        print("Status:", status)

    except InvalidScoreError as error:
     print("\nError for", name, ":", error)