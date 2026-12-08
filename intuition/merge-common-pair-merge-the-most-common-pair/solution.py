from collections import Counter

def merge_once(tokens):
    if len(tokens) < 2:
        return tokens

    freq = Counter()
    last_used = {}

    for i in range(1, len(tokens)):
        key = (tokens[i-1], tokens[i])

        if i - 1 > last_used.get(key, -1):
            freq[key] += 1
            last_used[key] = i

    top_key = freq.most_common(1)[0][0]

    res = []
    i = 0

    while i < len(tokens):
        if i + 1 < len(tokens) and (tokens[i], tokens[i+1]) == top_key:
            res.append(tokens[i] + tokens[i+1])
            i += 2
        else:
            res.append(tokens[i])
            i += 1

    return res