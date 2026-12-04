"""Simulation for six non-overlapping intervals under a Gaussian PDF.

This program randomly creates twelve intervals of length 8/36 on [0, 8],
computes the total area under the Normal(4,1) distribution over those intervals,
and compares the total area to the expected value 1/3 for 1000 random trials.
"""

import math
import random
from typing import List


# Simulation settings: twelve intervals fit inside [0, 8], and each has length 8/36.
# A center is half an interval length from either endpoint to keep its interval
# inside [0, 8].
NUM_INTERVALS = 12
INTERVAL_LENGTH = 8 / 36
MIN_CENTER = INTERVAL_LENGTH / 2
MAX_CENTER = 8 - INTERVAL_LENGTH / 2
EXPECTED_AREA = 1 / 3
TRIALS = 1000


def normal_interval_area(left: float, right: float) -> float:
    """Calculate the area under the N(4, 1) curve between two endpoints.

    The error function gives the exact integral of the normal distribution
    between ``left`` and ``right``.
    """
    scale = math.sqrt(2)
    return 0.5 * (
        math.erf((right - 4) / scale) - math.erf((left - 4) / scale)
    )


def generate_centers(rng: random.Random) -> List[float]:
    """Randomly choose twelve centers whose intervals do not overlap.

    Centers are sorted so neighboring ones can be checked. If any pair is too
    close, discard the set and try again.
    """
    while True:
        centers = sorted(
            rng.uniform(MIN_CENTER, MAX_CENTER) for _ in range(NUM_INTERVALS)
        )
        if all(
            centers[index + 1] - centers[index] >= INTERVAL_LENGTH
            for index in range(len(centers) - 1)
        ):
            return centers


def run_simulation(trials: int = TRIALS) -> None:
    """Run the requested number of trials and print summary statistics.

    Each trial generates a new valid set of centers, sums the areas of their
    intervals, and compares that sum with the expected area of 1/3.
    """
    # Reject invalid input instead of attempting a simulation with no trials.
    if trials <= 0:
        raise ValueError("trials must be a positive integer")

    # Set up a random-number generator and lists for the results and later summaries.
    rng = random.Random()
    over_count = 0
    under_count = 0
    equal_count = 0
    relative_errors: List[float] = []

    # Run each experiment: generate intervals, calculate their total area, and
    # record the difference from the expected 1/3 area.
    for trial in range(1, trials + 1):
        centers = generate_centers(rng)
        total_area = sum(
            normal_interval_area(
                center - INTERVAL_LENGTH / 2,
                center + INTERVAL_LENGTH / 2,
            )
            for center in centers
        )
        relative_error = abs(total_area - EXPECTED_AREA) / EXPECTED_AREA
        relative_errors.append(relative_error)

        # Count whether this trial's total is above, below, or exactly 1/3.
        if total_area > EXPECTED_AREA:
            over_count += 1
        elif total_area < EXPECTED_AREA:
            under_count += 1
        else:
            equal_count += 1

    # Report the observed probabilities (counts divided by the number of trials).
    print()
    print(f"Trials: {trials}")
    print(f"Expected area threshold: {EXPECTED_AREA:.6f}")
    print(
        f"Over 1/3:  {over_count} ({over_count / trials:.1%})"
    )
    print(
        f"Under 1/3: {under_count} ({under_count / trials:.1%})"
    )
    print(
        f"Equal to 1/3: {equal_count} ({equal_count / trials:.1%})"
    )

    # Average the relative errors across all trials and display the result.
    average_relative_error = sum(relative_errors) / trials
    print(f"Average relative error: {average_relative_error:.2%}")

    # Show the cumulative share of trials whose total area was within each
    # percentage tolerance of 1/3.
    print()
    print(f"{'Relative error':>18}  {'Trials':>8}  {'Percent':>8}")
    print("-" * 40)
    for threshold in (0.01, 0.03, 0.05, 0.10, 0.15, 0.20):
        count = sum(1 for error in relative_errors if error <= threshold)
        print(
            f"{f'<= {threshold * 100:.0f}%':>18}  {count:>8}  {count / trials:>7.1%}"
        )

    # Also count trials whose area differed from 1/3 by more than 25%.
    over_25_count = sum(1 for error in relative_errors if error > 0.25)
    print(f"{'> 25%':>18}  {over_25_count:>8}  {over_25_count / trials:>7.1%}")


if __name__ == "__main__":
    # Start the default 1000-trial simulation when this file is run directly.
    run_simulation()