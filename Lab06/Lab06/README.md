# Lab 6 — Engineering Faculty Roster

ENGR 221 | Cristofer Rojas | Updated November 16, 2026

This project demonstrates **trees** and **hash maps** by displaying the School of Engineering's programs and faculty. Enter a professor's last name and press **Enter** to display their name, title, and office.

## Files
- `engr_faculty.py`: loads spreadsheet data into a dictionary, builds the school/program/faculty tree, and launches the application.
- `tree_node.py`: defines tree nodes and implements adding/removing children, leaf checks, depth, height, and recursive search.
- `faculty_visualizer.py`: draws the tree and performs fast dictionary lookups for typed names.
- `professor.py`: provided Professor class and enumerations.
- `preferences.py`: provided display and file-path settings.
- `faculty_list.xlsx`: provided faculty data.
- `headshots/`: provided professor portraits.
- `tests/`: provided pytest tests.
- `answers.txt`: responses to assignment questions.

## Setup and run
From the `Lab06` directory, install dependencies and launch:

```bash
python -m pip install pandas openpyxl pygame pytest
python engr_faculty.py
```

On Windows, `py` can be used in place of `python`. Run the provided tree tests with:

```bash
python -m pytest -v tests/treenode_tests.py
```

## Usage
Type a last name (for example, `Chen`) in the gray box and press Enter. Unknown names show `No record for ...`. Close the window to quit.

## Implementation notes
The dictionary provides average O(1) last-name lookup; the tree represents the school hierarchy and supports recursive search. The provided NodeType spelling `PROGAM` is preserved for compatibility with the supplied tests.
