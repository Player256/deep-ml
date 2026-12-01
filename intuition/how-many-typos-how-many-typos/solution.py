def typos(a, b):
    # a: the word that was typed, e.g. "kiten"
    # b: a dictionary word to compare it with, e.g. "kitten"
    # return the fewest single-letter fixes (replace one letter, insert one, or delete one) that turn a into b
    if len(a) == 0:
        return len(b)
    
    if len(b) == 0:
        return len(a)
    
    if a[-1] == b[-1]:
        return typos(a[:-1], b[:-1])
    
    return min(
        1 + typos(a[:-1], b[:-1]), 
        1 + typos(a[:-1], b),
        1 + typos(a, b[:-1])
    )