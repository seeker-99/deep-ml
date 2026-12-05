
    # score: one student's mark
    # class_scores: every mark in their class, theirs 

def standout(score, class_scores):
        mean = sum(class_scores) / len(class_scores)
        total = 0
        for x in class_scores:
            total += (x - mean) ** 2

            std = (total / len(class_scores)) ** 0.5

        return (score - mean) / std