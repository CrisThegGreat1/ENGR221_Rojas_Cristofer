# Computer Parts Catalog
Extract the ZIP, open the ComputerParts folder in VS Code, and run `py main.py` from the terminal on Windows. Requires standard Python 3 with Tkinter. Search in the application window. To run the unit tests, use `py -m unittest -v`.

Expand Computers → Laptops or Desktops → category → part. Search **358H** to view processor specifications or **RTX 4060** to compare laptop and desktop entries. The search bar filters the tree as you type. Each leaf displays its imported fields, context, and manufacturer source. Click Clear to browse again.

The starter data contains 132 placements, 127 distinct names and 25 categories. Manufacturer options can be mutually exclusive. Shared peripherals can appear on both branches. The JSON is an offline snapshot with a source URL for each record.

Use Add part to enter a platform, category, name, and one specification per line (for example, Capacity = 1 TB). Select a leaf and click Delete part to remove that placement. Edits persist in data/my_parts.json. Close the program and rename that file to restore the original dataset. Use one editor session at a time.

## Updated CPU and GPU coverage
Search i9, Ryzen, RTX 50 series, or a model such as 14900HX, Ryzen 7 250 or RTX 5060. The expansion JSON adds 34 placements with their manufacturer links. To upgrade an edited catalog, close the app and copy data/my_parts.json from the old folder to data/ in the new folder. Opening a version 1 save merges new models while retaining custom entries and earlier deletions. Subsequent saves use version 2.
