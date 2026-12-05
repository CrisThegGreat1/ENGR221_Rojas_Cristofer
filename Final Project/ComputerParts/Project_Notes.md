# ENGR 221 project notes
The general tree mirrors the Lab 6 faculty roster. Computers is the root, Laptops and Desktops are its immediate children, and each platform contains categories with part objects at their leaves. Nodes store their parent and children and support height, depth, find and preorder traversal.

| Structure | Strength | Limitation for this project |
|---|---|---|
| List | Stores an ordered collection of siblings | Lookup by arbitrary model requires a scan |
| Linked list | Efficient splicing with a known predecessor | Locating records requires walking links |
| Stack / queue | Supports depth-first or breadth-first exploration | Supplies an access order without storing membership |
| General tree | Represents the requested hierarchy directly | Partial-name queries visit the catalog |
| Dictionary | Exact model-name lookup averages O(1) before returning matches | Cannot independently represent a part's placement |
| Binary search tree | Efficient ordered lookup when balanced | Can become linear in height and binary ordering differs from group membership |
| 2-3-4 tree | Keeps ordered lookup logarithmic | Split and merge logic adds complexity |
| Heap | Quickly retrieves a minimum or maximum | Does not group components by platform |
| Graph | Could represent compatibility relationships | Would require additional compatibility data |

The model-name dictionary maps to lists of nodes so shared products remain searchable in either branch. Preorder traversal takes O(N) for N nodes. Partial searches scan all parts. Insert checks a platform's categories and the existing names in the relevant bucket. Delete also updates the parent group, pruning empty categories. Edits stage a fresh catalog and save a complete working file. This costs more than an individual in-memory update but keeps the original dataset recoverable.

Demonstration: browse both branches, search 358H, compare the two RTX 4060 products, add a temporary part, restart, find it, then delete it. Run test_catalog.py to exercise these data operations.

Sources are listed on every record in data/parts.json. Specifications are published values rather than measured performance. ChatGPT helped assemble the seed, implement the program, and draft the tests and project notes. Describe your own contributions in the submitted report.
