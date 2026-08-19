"""
Reproducibility runner for the SvanM2 leg optimization project.

Runs the main verification and result-generation steps in a
fixed, reproducible order.
"""

import subprocess
import sys


COMMANDS = [
    [
        sys.executable,
        "-m",
        "pytest",
        "tests",
        "-v",
    ],
    [
        sys.executable,
        "-m",
        "src.metrics.numerical_verification",
    ],
    [
        sys.executable,
        "-m",
        "src.dynamics.mass_matrix",
    ],
    [
        sys.executable,
        "-m",
        "src.dynamics.dynamic_model",
    ],
    [
        sys.executable,
        "-m",
        "src.dynamics.force_mapping",
    ],
    [
        sys.executable,
        "-m",
        "src.metrics.angle_sweep",
    ],
    [
        sys.executable,
        "-m",
        "src.plots.angle_torque_plot",
    ],
]


def run_command(command):
    print("\n" + "=" * 60)
    print("RUNNING:")
    print(" ".join(command))
    print("=" * 60)

    result = subprocess.run(command)

    if result.returncode != 0:
        print("\nFAILED:")
        print(" ".join(command))
        return False

    print("\nPASSED")
    return True


def main():

    print("SVANM2 LEG OPTIMIZATION")
    print("REPRODUCIBILITY WORKFLOW")

    for command in COMMANDS:

        success = run_command(command)

        if not success:
            print("\nWorkflow stopped because a command failed.")
            sys.exit(1)

    print("\n" + "=" * 60)
    print("ALL REPRODUCIBILITY STEPS PASSED")
    print("=" * 60)


if __name__ == "__main__":
    main()