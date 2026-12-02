def keep(chances, share):
    # chances: one per word, adding up to 1
    # share: how much of the chance the kept words should cover
    # return the indexes of the words to keep
    indexed = list(enumerate(chances))
    indexed.sort(key=lambda x: x[1], reverse=True)
    kept = []
    total = 0

    for index, chance in indexed:
        kept.append(index)
        total += chance

        if total >= share:
            break

    return kept

