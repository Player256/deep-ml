def filter_score(precision, recall):
    # precision: share of flagged emails that really are spam
    # recall: share of all spam that got flagged
    # return one score from 0 (useless) to 1 (perfect)
    if recall == 0.0:
        return 0
    if precision == 0.0:
        return 0
    return 2 / (1/precision + 1/recall)
