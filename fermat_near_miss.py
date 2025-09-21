"""
Fermat Near Miss Finders

This program searches for near misses of Fermat's Last Theorem:
x^n + y^n ≈ z^n  for n > 2

Compared to Version 1, this version is structured with helper functions
and emphasizes readability and modular design.

Author: Samba Siva Rao Komerisetti & Pavan Kalyan Yerramsetti
Date: 9/21/2025
Subject: Software Engineering - Assignment 1
"""

import math

def find_near_misses(n: int, k: int):
    smallest_relative_miss = float("inf")
    best = None

    for x in range(10, k + 1):
        for y in range(10, k + 1):
            total = x ** n + y ** n
            z = round(total ** (1 / n))

            candidates = [(z, abs(total - z ** n)), (z + 1, abs(total - (z + 1) ** n))]
            chosen_z, miss = min(candidates, key=lambda item: item[1])

            relative_miss = miss / total
            print(f"x: {x}, y: {y}, z: {chosen_z}, Miss: {miss}, Relative Miss: {relative_miss:.7f}")

            if relative_miss < smallest_relative_miss:
                smallest_relative_miss = relative_miss
                best = (x, y, chosen_z, miss, relative_miss)

    return best


def main():
    n = int(input("Enter the value of n (2 < n < 12): "))
    if not (2 < n < 12):
        print("Invalid input. n must be between 2 and 12.")
        return

    k = int(input("Enter the value of k (k > 10): "))
    if k <= 10:
        print("Invalid input. k must be greater than 10.")
        return

    best_x, best_y, best_z, miss, rel_miss = find_near_misses(n, k)
    print("\nBest Near Miss:")
    print(f"x: {best_x}, y: {best_y}, z: {best_z}, Miss: {miss}, Relative Miss: {rel_miss:.7f}")


if __name__ == "__main__":
    main()
