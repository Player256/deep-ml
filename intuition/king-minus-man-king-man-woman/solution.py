import numpy as np

def complete(a, b, c, vectors):
    # "a is to b as c is to ?", e.g. complete("man", "king", "woman", vectors)
    # a, b, c: words: a is to b as c is to ?
    # vectors: {"man": [1.0, 1.0], "king": [4.0, 1.0], ...}
    # return a word: the closest word to c
    a_vec = np.array(vectors[a])
    b_vec = np.array(vectors[b])
    c_vec = np.array(vectors[c])

    target = c_vec + b_vec - a_vec
    
    best_word = None
    best_sim = -float("inf")
    for word in vectors:
        if word in (a, b, c):
            continue

        v = np.array(vectors[word])
        sim = np.dot(v, target) / (
            np.linalg.norm(v) * np.linalg.norm(target)
        )

        if sim > best_sim:
            best_sim = sim
            best_word = word

    return best_word