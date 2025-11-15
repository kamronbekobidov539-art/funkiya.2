def average_scores(students):
    result = {}
    for name, scores in students.items():
        s = sum(scores.values()) / len(scores)
        result[name] = s
    return result
