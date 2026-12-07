# Author: Cristofer Rojas
# Last updated: September 25, 2026
# Implements and times three in-place sorts and yields index pairs for the carrot visualizer.

import random
import time

from preferences import Preferences

class SortingAlgorithms:
    def __init__(self):
        """Start with an empty array, no active sort, and no highlighted bars."""  # Initial state.
        # The algorithm to sort
        self.array = []

        # Any indices to highlight
        self.inner_idx = -1
        self.outer_idx = -1 

        # A string representing the current sorting algorithm
        self.current_alg = None

        # Store the method of the sorting algorithm being run
        self.alg_method = None
    
    def create_new_array(self, length=Preferences.NUM_ELEMENTS) -> list:
        """ Create a new array to sort """
        return [random.randint(0, Preferences.MAX_VAL) \
                      for _ in range(length)]
    
    def get_next_step(self) -> None:
        """ Updates the value of self.selected_idx whenever we reach 
            a "yield" statement in any of the below sorting algorithms. """
        
        try:
            # Treats the current sorting algorithm as an iterator
            # and sets self.selected_idx to be the next "element"
            self.outer_idx, self.inner_idx = next(self.alg_method)
        # Clear the selected_idx value when we reach the end of the method
        except StopIteration:
            self.outer_idx, self.inner_idx = -1, -1

    def restart(self, new_alg, length=Preferences.NUM_ELEMENTS) -> None:
        """ Restart the sorting process with the new algorithm. 
            Creates a new array to sort. """
        
        self.current_alg = new_alg
        self.alg_method = {
            "selection" : self.selection_sort,
            "insertion" : self.insertion_sort,
            "bubble" : self.bubble_sort
        }[self.current_alg]()
        self.array = self.create_new_array(length)
        self.outer_idx, self.inner_idx = -1, -1

    def selection_sort(self):  # Fill the sorted prefix one minimum at a time.
        """Yield the indices examined while selecting each minimum."""  # Visualization contract.
        n = len(self.array)  # Cache the number of positions.
        for i in range(n):  # Position i is the next slot to fill.
            yield -1, i  # Highlight the start of the unsorted suffix.
            min_idx = i  # Start with the first remaining value as the minimum.
            for j in range(i + 1, n):  # Search the rest of the suffix.
                yield min_idx, j  # Show the current minimum and its challenger.
                if self.array[j] < self.array[min_idx]:  # Compare their values.
                    min_idx = j  # Remember the smaller candidate.
            self.array[i], self.array[min_idx] = self.array[min_idx], self.array[i]  # Place the minimum at i.
            yield i, min_idx  # Display the two positions after placement.

    def insertion_sort(self):  # Grow a sorted prefix from left to right.
        """Slide each new value left until its neighbors are in order."""  # In-place insertion sort.
        for i in range(1, len(self.array)):  # The first value already forms a sorted prefix.
            j = i  # Track the value being inserted as it moves.
            while j > 0:  # Stop at the beginning of the prefix.
                yield j - 1, j  # Highlight the neighboring values before comparing.
                if self.array[j - 1] <= self.array[j]:  # The new value belongs after this neighbor.
                    break  # The prefix through i is now sorted.
                self.array[j - 1], self.array[j] = self.array[j], self.array[j - 1]  # Move the new value left.
                yield j - 1, j  # Show the pair immediately after the swap.
                j -= 1  # Follow the inserted value to its new index.

    def bubble_sort(self):  # Sort the shared array one adjacent comparison at a time.
        """Move the largest remaining value to the end of each pass."""  # Bubble sort.
        n = len(self.array)  # Count the positions to sort.
        for i in range(n - 1):  # Each pass fixes one more position on the right.
            for j in range(n - 1 - i):  # Skip the suffix already in final order.
                yield j, j + 1  # Highlight the neighbors before comparing.
                if self.array[j] > self.array[j + 1]:  # Equal neighbors stay in their original order.
                    self.array[j], self.array[j + 1] = self.array[j + 1], self.array[j]  # Move the larger value right.
                    yield j, j + 1  # Display the exchanged values.

    def get_runtime(self) -> float:
        """ Returns the length of time (in seconds) that it took for 
            the function_to_run to sort a list of length list_length """

        # Get the time before running
        start_time = time.perf_counter()  # Read the high-resolution clock for elapsed time.
        # Sort the given list
        for _ in self.alg_method:
            pass
        # Get the time after running
        end_time = time.perf_counter()  # Read the high-resolution clock for elapsed time.
        # Return the difference
        return end_time - start_time

if __name__ == "__main__":
    s = SortingAlgorithms()
    s.restart("selection", 100)
    print(s.get_runtime())