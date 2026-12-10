# [ISEF 2027] 
# Follow the instructions on the written report.
# On the right, press download (the down arrow icon).
# After having Python 3.15 installed, open the "Files" app and double click the "main.py" download.

# Imports for type definitions
from array import array
from collections.abc import Callable

# Used for benchmarking
import time

# Used to generate trials to test the sorts
import random

# ---------------------------------------------------------------------------------------- #
# Sorting Algorithms                                                                       #
# ---------------------------------------------------------------------------------------- #

"""
This sort compares every single possible pair of two numbers,
compares if the one on the left is greater than the one on the right,
and then swaps them if that is the case.

It's called "bubble" sort because the unsorted numbers (like bubbles) rise to the top.

Time complexity: O(n^2)
"""
def bubble_sort(numbers: array[int]):
    for i in range(len(numbers)):
        for j in range(len(numbers)):
            if numbers[i] < numbers[j]:
                numbers[i], numbers[j] = numbers[j], numbers[i]

"""
This sort goes through each number left to right,
compares it with every number to the left of it until a lower number is found,
then puts it in that spot, as if it were being "inserted" into place.

Time complexity: O(n^2)
"""
def insertion_sort(numbers: array[int]):
    length = len(numbers)
    if length <= 1:
        return
    
    for i in range(1, length):
        key = numbers[i]         
        j = i - 1

        while j >= 0 and key < numbers[j]: 
            numbers[j + 1] = numbers[j]
            j -= 1
        
        numbers[j + 1] = key   

"""
This sort splits up a list continuously,
sorts each mini-array,
then combines each sorted mini-array back together,
repeating until the whole array is sorted.

This version of merge sort does not use multi-threading.

Time complexity: O(n log n)
"""
def merge_sort(numbers: array[int]):
    def merge(numbers: array[int], index_left: int, index_middle: int, index_right: int):
        n1 = index_middle - index_left + 1
        n2 = index_right - index_middle

        numbers_left = [0] * n1
        numbers_right = [0] * n2

        for i in range(n1):
            numbers_left[i] = numbers[index_left + i]
        for j in range(n2):
            numbers_right[j] = numbers[index_middle + 1 + j]

        i = 0
        j = 0
        k = index_left

        while i < n1 and j < n2:
            if numbers_left[i] <= numbers_right[j]:
                numbers[k] = numbers_left[i]
                i += 1
            else:
                numbers[k] = numbers_right[j]
                j += 1
            k += 1

        while i < n1:
            numbers[k] = numbers_left[i]
            i += 1
            k += 1
        while j < n2:
            numbers[k] = numbers_right[j]
            j += 1
            k += 1

    def merge_sort_recursive(numbers: array[int], index_left: int, index_right: int):
        if index_left < index_right:
            index_middle = index_left + (index_right - index_left) // 2
            merge_sort_recursive(numbers, index_left, index_middle)
            merge_sort_recursive(numbers, index_middle + 1, index_right)
            merge(numbers, index_left, index_middle, index_right)

    merge_sort_recursive(numbers, 0, len(numbers) - 1)

"""
This sort picks a pivot,
moves the numbers less than the pivot to the left of it,
moves the numbers greater than the pivot to the right of it,
then continues doing so recursively for both the left and the right until everything is sorted.

Time complexity: O(n log n)
"""
def quick_sort(numbers: array[int]):
    def partition(numbers: array[int], low: int, high: int):
        pivot = numbers[high]
        i = low - 1

        for j in range(low, high):
            if numbers[j] <= pivot:
                i += 1
                numbers[i], numbers[j] = numbers[j], numbers[i]

        numbers[i + 1], numbers[high] = numbers[high], numbers[i + 1]

        return i + 1

    def quick_sort_recursive(numbers: array[int], low: int, high: int):
        if low < high:
            p = partition(numbers, low, high)
            quick_sort_recursive(numbers, low, p - 1)
            quick_sort_recursive(numbers, p + 1, high)

    quick_sort_recursive(numbers, 0, len(numbers) - 1)

"""
Returns if a list is sorted from least to greatest.
"""
def verify_list_is_sorted(numbers: array[int]) -> bool:
    # Search through all adjacent pairs of numbers
    for i in range(len(numbers) - 1):
        # If the number on the left is greater on the number on the right, it is not sorted
        # If they are equal, that still counts as sorted
        if numbers[i] > numbers[i + 1]:
            return False

    return True

# ---------------------------------------------------------------------------------------- #
# Random Numbers & Testing                                                                 #
# ---------------------------------------------------------------------------------------- #

"""
Returns a list containing lists of random numbers (called trials) for testing.

[repeated_trials]: how many trials there will be.
[list_length]: the amount of random numbers in each trial.
[random_min]: the minimum possible random number that can be generated.
[random_max]: the maximum possible random number that can be generated.
[random_seed]: the seed of the RNG (setting it as the same number means it will produce the same output every single program run)
"""
def generate_trials(repeated_trials: int, list_length: int, random_min: int, random_max: int, random_seed: int) -> array[array[int]]:
    # Set the seed to create consistent results for the RNG
    # Example: if you did generate_trials(..., random_seed = 1), then it will produce the same random numbers every time you run the program
    random.seed(random_seed)

    # Stores the list of trials
    trials = []

    # Generate [repeated_trials] amount of random numbers
    for _ in range(repeated_trials):
        # Stores a list of random numbers, and add it to the original trials list
        numbers = []
        trials.append(numbers)

        # Generate [list_length] amount of random numbers
        for _ in range(0, list_length):
            numbers.append(random.randint(random_min, random_max))

    return trials

"""
Given a sorting algorithm and a list of test arrays, returns a list of times spent sorting an array. 
"""
def test_performance(sort: Callable[[array[int]], None], tests: array[array[int]]) -> array[float]:
    # Stores all the recorded times for a sort
    times = []

    # Sort each test array 
    for i in range(len(tests)):
        # The test should be a copy to ensure the original array isn't sorted,
        # otherwise the test arrays will be sorted for future performance test giving them an advantage
        test = tests[i].copy()

        # Start benchmark
        start = time.perf_counter()
        # Sort
        sort(test)
        # End benchmark
        end = time.perf_counter()

        # Check if the list is correctly sorted
        if verify_list_is_sorted(test):
            # Add the time to the list
            times.append(end - start)
        else:
            # Time to debug...
            raise RuntimeError("List failed to sort: " + test)

    return times

"""
Finds the mean average of a list of sorting times (floats)
"""
def average_performance(times: array[float]):
    # Calculate total
    total = 0.0
    for i in range(len(times)):
        total += times[i]

    # Mean average = total / # of elements
    return total / len(times)

"""
Gets a natural number from the user (integers that are greater than 0)
"""
def input_natural_number(prompt: str):
    # Keep trying until the user gives a valid input
    while True:
        # Get raw input
        natural = input(prompt)

        # Converting strings to integers may give a ValueError!!
        try:
            natural = int(natural)
        except ValueError:
            print("Invalid integer. Please try again.")
            continue

        # Make sure it is greater than 0
        if natural > 0:
            return natural # Safe to return
        else:
            print("Integer is not greater than 0. Please try again.")

# ---------------------------------------------------------------------------------------- #
# Experiment                                                                               #
# ---------------------------------------------------------------------------------------- #

# Put in an infinite loop so the experiment can be simulated as many times as you'd like
while True:
    # Generate randomized number lists
    REPEATED_TRIALS = input_natural_number("Number of Repeated Trials (10 recommended): ")
    LIST_LENGTH = input_natural_number("Amount of Random Numbers per List (1000 recommended): ")
    RANDOM_SEED = 1
    RANDOM_MIN = -2048
    RANDOM_MAX = 2048
    tests = generate_trials(REPEATED_TRIALS, LIST_LENGTH, RANDOM_MIN, RANDOM_MAX, RANDOM_SEED)

    # Test sorts
    print("\nLoading Results...\n")
    results_bubble_sort = test_performance(bubble_sort, tests)
    results_insertion_sort = test_performance(insertion_sort, tests)
    results_merge_sort = test_performance(merge_sort, tests)
    results_quick_sort = test_performance(quick_sort, tests)

    # Output results
    print(f"Average for Bubble Sort: {average_performance(results_bubble_sort) * 1000:.5f} ms")
    for i in range(len(results_bubble_sort)):
        print(f"\t> Trial #{i + 1}:\t{results_bubble_sort[i] * 1000 : .5f} ms")
    print()

    print(f"Average for Insertion Sort: {average_performance(results_insertion_sort) * 1000:.5f} ms")
    for i in range(len(results_insertion_sort)):
        print(f"\t> Trial #{i + 1}:\t{results_insertion_sort[i] * 1000 : .5f} ms")
    print()

    print(f"Average for Merge Sort:  {average_performance(results_merge_sort) * 1000:.5f} ms")
    for i in range(len(results_merge_sort)):
        print(f"\t> Trial #{i + 1}:\t{results_merge_sort[i] * 1000 : .5f} ms")
    print()

    print(f"Average for Quick Sort:  {average_performance(results_quick_sort) * 1000:.5f} ms")
    for i in range(len(results_quick_sort)):
        print(f"\t> Trial #{i + 1}:\t{results_quick_sort[i] * 1000 : .5f} ms")
    print()
