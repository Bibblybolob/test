#!/usr/bin/env python3
"""Simple steps-per-unit calibration helper for FluidNC axes.

Formula:
new_steps = old_steps * (commanded_distance / measured_distance)
"""

from __future__ import annotations


def calc_new_steps(old_steps: float, commanded: float, measured: float) -> float:
    if measured == 0:
        raise ValueError("Measured distance cannot be 0.")
    if old_steps <= 0 or commanded <= 0 or measured <= 0:
        raise ValueError("All values must be positive numbers.")
    return old_steps * (commanded / measured)


def prompt_float(label: str) -> float:
    value = input(label).strip()
    return float(value)


def main() -> None:
    print("FluidNC Step Calibration Helper")
    print("Use measured travel from each axis test to compute new steps_per_mm.")
    print("For rotary A-axis, use degrees in place of mm.")
    print()

    while True:
        axis = input("Axis name (X/Y/Z/A, or Q to quit): ").strip().upper()
        if axis == "Q":
            break

        try:
            old_steps = prompt_float("Current steps_per_mm: ")
            commanded = prompt_float("Commanded move (mm or deg): ")
            measured = prompt_float("Measured move (mm or deg): ")
            new_steps = calc_new_steps(old_steps, commanded, measured)
        except ValueError as exc:
            print(f"Input error: {exc}")
            print()
            continue

        print(f"New {axis} steps_per_mm: {new_steps:.6f}")
        print("Update esp32-4axis.yaml, reboot FluidNC, and retest once.")
        print()


if __name__ == "__main__":
    main()
