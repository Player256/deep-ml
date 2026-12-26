# def combine(base_chance, clue_chances):
#     # base_chance: chance it was the dog before any clue
#     # clue_chances: chance it was the dog with each clue alone (same base)
#     # return the chance it was the dog with all the clues

def combine(base_chance, clue_chances):
    odds = base_chance / (1 - base_chance)

    for clue in clue_chances:
        clue_odds = clue / (1 - clue)
        odds *= clue_odds / (base_chance / (1 - base_chance))

    return odds / (1 + odds)