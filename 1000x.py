"""Simulation for three non-overlapping intervals under a Gaussian PDF.

This program randomly creates three intervals of length 8/9 on the interval [0, 8],
computes the total area under the Normal(4,1) distribution over those intervals,
and compares the total area to the expected value 1/3 for 1000 random trials.
"""

import math
import random
from typing import List, Tuple


# These constants define the interval length and valid center range.
# The centers must stay between 4/9 and 68/9 so each interval starts at or after 0
# and ends at or before 8, while keeping the intervals 8/9 apart.
INTERVAL_LENGTH = 8 / 9
MIN_CENTER = 4 / 9
MAX_CENTER = 68 / 9
EXPECTED_AREA = 1 / 3
TRIALS = 1000


def normal_interval_area(left: float, right: float) -> float:
    """Return the area under the N(4,1) PDF from left to right.

    The Gaussian PDF is integrated using the error function, which gives the exact
    area under the normal curve between two points.
    """
    scale = math.sqrt(2)
    return 0.5 * (
        math.erf((right - 4) / scale) - math.erf((left - 4) / scale)
    )


def generate_centers(rng: random.Random) -> List[float]:
    """Choose three valid centers whose intervals do not overlap.

    A center is valid only if all three centers are spaced at least 8/9 apart,
    ensuring the corresponding intervals remain disjoint.
    """
    while True:
        centers = sorted(
            rng.uniform(MIN_CENTER, MAX_CENTER) for _ in range(3)
        )
        if all(
            centers[index + 1] - centers[index] >= INTERVAL_LENGTH
            for index in range(len(centers) - 1)
        ):
            return centers


def run_simulation(trials: int = TRIALS) -> None:
    """Run the simulation and print the trial-by-trial results.

    Each trial picks new interval centers, calculates the total area, and records
    whether the result is greater than, less than, or equal to the expected value.
    """
    if trials <= 0:
        raise ValueError("trials must be a positive integer")

    # These counters track how many trials were over, under, or equal to 1/3.
    rng = random.Random()
    over_count = 0
    under_count = 0
    equal_count = 0
    relative_errors: List[float] = []
    trial_details: List[Tuple[int, float, float]] = []
    results: List[Tuple[int, float, float, float, float, str]] = []

    # Repeat the experiment for the requested number of trials.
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
        trial_details.append((trial, total_area, relative_error))

        # Compare the total area to the expected area 1/3.
        if total_area > EXPECTED_AREA:
            over_count += 1
            comparison = "Over"
        elif total_area < EXPECTED_AREA:
            under_count += 1
            comparison = "Under"
        else:
            equal_count += 1
            comparison = "Equal"

        # Save the result from this trial so the table can be displayed.
        results.append(
            (trial, centers[0], centers[1], centers[2], total_area, comparison)
        )

    # Print the table of all 1000 simulation results.
    

    # Summarize the probability of being over or under the expected area.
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

    # Evaluate how close the total areas are to 1/3 across the trial set.
    # The percentages below are cumulative: each row reports how many trials had a
    # relative error less than or equal to the stated tolerance.
    print()
    print(f"{'Relative error':>18}  {'Trials':>8}  {'Percent':>8}")
    print("-" * 40)
    for threshold in (0.01,0.03, 0.05, 0.10, 0.15, 0.20, ):
        count = sum(1 for error in relative_errors if error <= threshold)
        print(
            f"{f'<= {threshold * 100:.0f}%':>18}  {count:>8}  {count / trials:>7.1%}"
        )

    over_25_count = sum(1 for error in relative_errors if error > 0.25)
    print(f"{'> 25%':>18}  {over_25_count:>8}  {over_25_count / trials:>7.1%}")

    close_trials = [
        (trial, total_area, relative_error)
        for trial, total_area, relative_error in trial_details
        if relative_error <= 0.01
    ]
    print()
    print("Trials with relative error <= 1%:")
    if not close_trials:
        print("None")
    else:
        print(f"{'Trial':>5}  {'Total area':>12}  {'Relative error':>13}")
        for trial, total_area, relative_error in close_trials:
            print(
                f"{trial:5}  {total_area:12.8f}  {relative_error:12.2%}"
            )


if __name__ == "__main__":
    """Run the simulation when the file is executed directly."""
    run_simulation()


    #print(
     #       f"{'Trial':>5}  {'Center 1':>10}  {'Center 2':>10}  "
      #      f"{'Center 3':>10}  {'Total area':>12}  Comparison"
       # )
        #print("-" * 78)
        #for trial, center_1, center_2, center_3, total_area, comparison in results:
          #  print(
        #        f"{trial:5}  {center_1:10.6f}  {center_2:10.6f}  "
      #          f"{center_3:10.6f}  {total_area:12.8f}  {comparison}"
     #       )