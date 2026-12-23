"""Illustrative ranking only. Invented inputs and weights, no health data."""
from dataclasses import dataclass
from math import isfinite


@dataclass(frozen=True)
class Candidate:
    name: str
    km: float
    stars: float
    reviews: int


EXAMPLES = (
    Candidate("A", 0.3, 4.0, 40),
    Candidate("B", 1.2, 4.9, 100),
    Candidate("C", 0.8, 5.0, 1),
)


def score(c, distance_weight):
    if not 0 <= distance_weight <= 1:
        raise ValueError("Weight must be between 0 and 1")
    if not isfinite(c.km) or c.km < 0 or not 0 <= c.stars <= 5:
        raise ValueError("Check distance and rating")
    if not isinstance(c.reviews, int) or c.reviews < 0:
        raise ValueError("Review count must be a nonnegative integer")
    proximity = max(0, 1 - c.km / 3)
    # Shrink sparse ratings toward 4 stars, with 10 prior observations.
    review = (c.stars * c.reviews + 40) / (c.reviews + 10) / 5
    return distance_weight * proximity + (1 - distance_weight) * review


def rank(candidates, distance_weight):
    rows = [(c, score(c, distance_weight)) for c in candidates]
    return sorted(rows, key=lambda row: (-row[1], row[0].km, row[0].name))


if __name__ == "__main__":
    for weight in (0.7, 0.3):
        print(f"Distance weight {weight:.0%}")
        for candidate, value in rank(EXAMPLES, weight):
            print(f"{candidate.name}: {value:.3f}")
