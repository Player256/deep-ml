# import math

# def split_score(left, right):
#     # left, right: the labels ("toxic" or "safe") on each side
#     # return how many yes/no questions the split saved, on average
#     pass


import math

def entropy(labels):
    n = len(labels)
    if n == 0:
        return 0

    p = labels.count("toxic") / n

    if p == 0 or p == 1:
        return 0

    return -p * math.log2(p) - (1-p) * math.log2(1-p)


def split_score(left, right):
    all_labels = left + right
    n = len(all_labels)

    before = entropy(all_labels)

    after = (
        len(left) / n * entropy(left)
        + len(right) / n * entropy(right)
    )

    return before - after
