# Lab 3 - Sorting carrots

Cristofer Rojas | ENGR 221 | September 25, 2026

## Run the visualizer

Extract the ZIP, open a terminal in the extracted Lab3 folder, and run:

```sh
python -m pip install pygame  # Install the graphics dependency for this interpreter.
python controller.py          # Launch the sorting visualizer.
```

The window starts empty. Press **S** for selection sort, **I** for insertion sort,
or **B** for bubble sort to generate a list of carrots. Press **Right Arrow** or
**L** to advance one step. **Space** toggles continuous playback. **R** generates
a fresh list for the active algorithm. Close the window to quit.

## Files

| File | Purpose | Lab work |
| --- | --- | --- |
| sorting_algorithms.py | Generates lists, yields sort steps, and measures elapsed sorting time. | Commented selection sort, implemented insertion and bubble sorts, documented initialization, and used a high-resolution timer. |
| controller.py | Handles keypresses, advances the active sort, and requests redraws. | Starter file |
| display.py | Draws carrots, labels, and highlights. | Starter file |
| preferences.py | Sets the list size, colors, image paths, and display settings. | Starter file |
| images/ | Contains the default, inner-index, and outer-index carrot sprites. | Starter assets |
| answers.txt | Contains the written answers, bubble sort trace, AI exercise, and runtime measurements. | Added |
| README.md | Explains setup, controls, and project contents. | Added |

To run the starter timing example, use `python sorting_algorithms.py`. It prints
the selection sort time in seconds for 100 random items. See Part 5 in
`answers.txt` for the comparison across algorithms and sizes.
