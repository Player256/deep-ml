import numpy as np

def move_shops(homes, shops):
    homes = np.asarray(homes, dtype=float)
    shops = np.asarray(shops, dtype=float)

    if len(shops) == 0:
        if len(homes) > 0:
            raise ValueError("Cannot assign homes without shops")
        return shops.copy()

    assignments = []

    for home in homes:
        distances = np.sum((shops - home) ** 2, axis=1)
        assignments.append(np.argmin(distances))

    assignments = np.array(assignments)

    new_shops = shops.copy()

    for i in range(len(shops)):
        customers = homes[assignments == i]

        if len(customers) > 0:
            new_shops[i] = np.mean(customers, axis=0)

    return new_shops