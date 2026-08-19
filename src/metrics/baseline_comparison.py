"""
Baseline versus recommended Pareto design comparison.
"""

import csv
import os

from src.optimize.multi_objective import (
    evaluate_design,
    select_recommended_design,
    generate_designs,
)

from config.baseline import (
    THIGH_LENGTH,
    SHANK_LENGTH,
    TRANSMISSION_RATIO,
)


OUTPUT_FILE = "results/baseline_vs_optimized.csv"


def main():

    os.makedirs(
        "results",
        exist_ok=True,
    )

    # Baseline evaluation
    baseline = evaluate_design(
        THIGH_LENGTH,
        SHANK_LENGTH,
        TRANSMISSION_RATIO,
    )

    # Generate Pareto designs
    results = generate_designs()

    pareto = [
        r for r in results
        if r["feasible"]
    ]

    # Find non-dominated set
    from src.optimize.multi_objective import pareto_front

    pareto = pareto_front(results)

    recommended = select_recommended_design(
        pareto
    )

    if recommended is None:
        raise RuntimeError(
            "No recommended Pareto design found."
        )

    metrics = [
        "l1",
        "l2",
        "gamma",
        "total_length",
        "force_capability",
        "workspace",
        "actuator_torque",
        "leg_mass",
    ]

    rows = []

    for metric in metrics:

        base_value = baseline[metric]
        optimized_value = recommended[metric]

        if abs(base_value) > 1e-12:

            improvement = (
                (
                    optimized_value
                    - base_value
                )
                / abs(base_value)
            ) * 100.0

        else:

            improvement = 0.0

        rows.append(
            {
                "Metric": metric,
                "Baseline": base_value,
                "Optimized": optimized_value,
                "Change_percent": improvement,
            }
        )

    with open(
        OUTPUT_FILE,
        "w",
        newline="",
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=[
                "Metric",
                "Baseline",
                "Optimized",
                "Change_percent",
            ],
        )

        writer.writeheader()
        writer.writerows(rows)

    print(
        "BASELINE VS OPTIMIZED COMPARISON"
    )

    print(
        "================================"
    )

    print(
        f"{'Metric':20s}"
        f"{'Baseline':>15s}"
        f"{'Optimized':>15s}"
        f"{'Change %':>15s}"
    )

    print(
        "-" * 65
    )

    for row in rows:

        print(
            f"{row['Metric']:20s}"
            f"{row['Baseline']:15.6f}"
            f"{row['Optimized']:15.6f}"
            f"{row['Change_percent']:15.2f}"
        )

    print(
        "\nRecommended design:"
    )

    print(
        f"l1 = {recommended['l1']:.4f} m"
    )

    print(
        f"l2 = {recommended['l2']:.4f} m"
    )

    print(
        f"gamma = {recommended['gamma']:.2f}"
    )

    print(
        "\nComparison saved to:"
    )

    print(OUTPUT_FILE)

    print(
        "\nComparison: PASS"
    )


if __name__ == "__main__":
    main()