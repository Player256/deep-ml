def pass_at_k(tries, correct, k):
    if tries - correct < k:
        return 1.0

    probability_all_wrong = 1.0

    for i in range(k):
        probability_all_wrong *= (tries - correct - i) / (tries - i)

    return 1 - probability_all_wrong