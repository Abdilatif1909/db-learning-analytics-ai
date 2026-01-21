def calculate_competence(submissions):
    if not submissions:
        return 0

    score = 0
    for sub in submissions:
        if sub.is_correct:
            score += 10 * sub.task.difficulty
        score -= 2 * sub.attempts
        score -= sub.time_spent / 60  # har minut uchun -1 ball

    return max(score, 0)
