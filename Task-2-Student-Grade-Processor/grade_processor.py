class InvalidScoreError(Exception):
    pass


def calculate_average(scores: list[float]) -> float:
    return sum(scores) / len(scores)


def get_highest_score(scores: list[float]) -> float:
    return max(scores)


def get_lowest_score(scores: list[float]) -> float:
    return min(scores)


def get_status(average: float) -> str:
    if average >= 50:
        return "Pass"
    else:
        return "Fail"


def validate_scores(scores: list[float]) -> None:
    if not scores:
        raise InvalidScoreError("Scores list cannot be empty.")

    for score in scores:
        if score < 0 or score > 100:
            raise InvalidScoreError(
                "Scores must be between 0 and 100."
            )