
from itertools import chain

# PART 1: FRAME OF DISCERNMENT AND MASS FUNCTION

A = frozenset({"A"})
B = frozenset({"B"})
C = frozenset({"C"})

AB = frozenset({"A", "B"})
AC = frozenset({"A", "C"})
BC = frozenset({"B", "C"})

ABC = frozenset({"A", "B", "C"})
empty = frozenset()

Theta = ABC

# Display names for subsets
names = {
    A: "A",
    B: "B",
    C: "C",
    AB: "AB",
    AC: "AC",
    BC: "BC",
    ABC: "ABC",
    empty: "Empty"
}

# All non-empty subsets
subsets = [A, B, C, AB, AC, BC, ABC]

print("FRAME OF DISCERNMENT:", Theta)


m1 = {
    A: 0.4,
    B: 0.2,
    C: 0.1,
    AB: 0.1,
    AC: 0.05,
    BC: 0.05,
    ABC: 0.1
}


def verifier_masse(m):
    total = sum(m.values())

    print("\nSum of masses:", round(total, 6))

    if abs(total - 1) < 1e-9:
        print("Valid mass function.")
        return True
    else:
        print("Invalid mass function.")
        return False


# Return the mass of a subset
def afficher_masse(m, x):
    return m.get(x, 0)


print("\n--- PART 1: MASS FUNCTION 1 ---")

for subset, mass in m1.items():
    print(f"m({names[subset]}) = {mass}")

verifier_masse(m1)


# PART 2: BELIEF AND PLAUSIBILITY

def Bel(m, x):
    total = 0

    for subset, mass in m.items():
        if subset.issubset(x):
            total += mass

    return total


def Pl(m, x):
    total = 0

    for subset, mass in m.items():
        if subset.intersection(x):
            total += mass

    return total


print("\n--- PART 2: BELIEF AND PLAUSIBILITY ---")

for hypothesis in [A, B, C]:
    print(f"\nHypothesis {names[hypothesis]}:")
    print("Bel =", round(Bel(m1, hypothesis), 4))
    print("Pl  =", round(Pl(m1, hypothesis), 4))


# PART 3: COMBINATION OF TWO SOURCES

m2 = {
    A: 0.1,
    B: 0.4,
    C: 0.2,
    AB: 0.1,
    AC: 0.05,
    BC: 0.05,
    ABC: 0.1
}


def construire_masses(m1, m2):

    table = {}

    print("\n--- INTERSECTION TABLE ---")

    header = ["m1/m2"] + [names[s] for s in m2]
    print("{:<10}".format(header[0]), end="")

    for col in header[1:]:
        print("{:<12}".format(col), end="")
    print()

    for x, mass1 in m1.items():

        print("{:<10}".format(names[x]), end="")

        for y, mass2 in m2.items():

            intersection = x.intersection(y)
            product = mass1 * mass2

            table[(x, y)] = (intersection, product)

            result_name = names[intersection]

            print(
                "{:<12}".format(
                    f"{result_name} ({product:.3f})"
                ),
                end=""
            )

        print()

    return table


def combiner(m1, m2):

    table = construire_masses(m1, m2)


    combined = {subset: 0 for subset in subsets}

    K = 0

    for (x, y), (intersection, product) in table.items():

        if intersection == empty:
            K += product
        else:
            combined[intersection] += product

    print("\nConflict K =", round(K, 6))

    if abs(1 - K) < 1e-12:
        print("Combination impossible: total conflict.")
        return None

    for subset in combined:
        combined[subset] /= (1 - K)

    print("\n--- COMBINED MASS FUNCTION ---")

    for subset, mass in combined.items():
        if mass > 0:
            print(f"m({names[subset]}) = {mass:.6f}")

    print("\nSum of combined masses:",
          round(sum(combined.values()), 6))


    best = max([A, B, C], key=lambda x: combined[x])

    print("\nMost likely cause of the failure:",
          names[best])

    return combined


print("\n--- CHECK MASS FUNCTION 2 ---")
verifier_masse(m2)

m_combined = combiner(m1, m2)


if m_combined is not None:

    print("\n--- BELIEF AND PLAUSIBILITY AFTER COMBINATION ---")

    for hypothesis in [A, B, C]:

        print(f"\nHypothesis {names[hypothesis]}:")
        print("Bel =", round(Bel(m_combined, hypothesis), 6))
        print("Pl  =", round(Pl(m_combined, hypothesis), 6))
