def ranking_score(scores, sick):
    # scores: the test's score for each patient, higher = more likely sick
    # sick: 1 if that patient is sick, 0 if healthy
    # return how well the scores rank sick above healthy:
    # 1 = perfect, 0.5 = coin flip, 0 = exactly backwards

    sick_scores = [s for s, label in zip(scores, sick) if label == 1]
    healthy_scores = [s for s, label in zip(scores, sick) if label == 0]

    if not sick_scores or not healthy_scores:
        return 0.5  # convention; AUC is otherwise undefined

    wins = 0
    total = 0

    for s in sick_scores:
        for h in healthy_scores:
            if s > h:
                wins += 1
            elif s == h:
                wins += 0.5
            total += 1

    return wins / total
