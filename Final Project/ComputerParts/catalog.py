"""Part records, a Lab 6 style general tree, and a model-name index."""
from collections import defaultdict
from dataclasses import dataclass, asdict
import json
from pathlib import Path
import re
from tempfile import NamedTemporaryFile


DATA = Path(__file__).resolve().parent / "data"
SEED = DATA / "parts.json"
EXPANSION = DATA / "parts_expansion.json"
WORKING = DATA / "my_parts.json"
PLATFORMS = ("Laptops", "Desktops")


def normalize(value):
    return " ".join(re.findall(r"[^\W_]+", value.casefold()))


@dataclass
class Part:
    platform: str
    category: str
    name: str
    specs: dict
    source: str = ""
    context: str = ""

    def __post_init__(self):
        if self.platform not in PLATFORMS or not all(map(normalize, (self.category, self.name))):
            raise ValueError("Choose a platform and enter a category and model name.")
        if not isinstance(self.specs, dict) or not self.specs or not all(
            isinstance(v, str) and v.strip() for pair in self.specs.items() for v in pair
        ):
            raise ValueError("Enter at least one specification with a label and value.")


class TreeNode:
    def __init__(self, name, data=None):
        self.name, self.data = name, data
        self.parent = None
        self.children = []

    def add_child(self, child):
        if child.parent is not None or child in self.ancestors():
            raise ValueError("Child must be detached and cannot be an ancestor.")
        self.children.append(child)
        child.parent = self

    def remove_child(self, child):
        if child in self.children:
            self.children.remove(child)
            child.parent = None

    def ancestors(self):
        node = self
        while node is not None:
            yield node
            node = node.parent

    def depth(self):
        return sum(1 for _ in self.ancestors()) - 1

    def height(self):
        return max((1 + c.height() for c in self.children), default=0)

    def is_leaf(self):
        return not self.children

    def traverse(self):
        yield self
        for child in self.children:
            yield from child.traverse()

    def find(self, name):
        return next((n for n in self.traverse() if normalize(n.name) == normalize(name)), None)

    def path(self):
        return "  ›  ".join(reversed([a.name for a in self.ancestors()]))


class Catalog:
    def __init__(self, parts=()):
        self.root = TreeNode("Computers")
        self.platforms = {name: TreeNode(name) for name in PLATFORMS}
        self.by_name = defaultdict(list)
        for branch in self.platforms.values():
            self.root.add_child(branch)
        for part in parts:
            self.insert(part)

    def insert(self, part):
        key = normalize(part.name)
        if any(n.data.platform == part.platform for n in self.by_name.get(key, [])):
            raise ValueError("This model already exists under that platform.")
        branch = self.platforms[part.platform]
        group = next((c for c in branch.children if normalize(c.name) == normalize(part.category)), None)
        if group is None:
            group = TreeNode(part.category)
            branch.add_child(group)
        node = TreeNode(part.name, part)
        group.add_child(node)
        self.by_name[key].append(node)
        return node

    def delete(self, node):
        key = normalize(node.name)
        if node not in self.by_name.get(key, []):
            raise ValueError("Select a part in this catalog.")
        self.by_name[key].remove(node)
        if not self.by_name[key]:
            del self.by_name[key]
        group = node.parent
        group.remove_child(node)
        if group.is_leaf():
            group.parent.remove_child(group)

    def search(self, query):
        key = normalize(query.replace("’", "'"))
        key = re.sub(r"\bi9(?: s|s)\b", "i9", key)
        key = re.sub(r"\b(?:rizeon|ryzon|ryzen)\b", "ryzen", key)
        key = re.sub(r"\b(?:rtx )?(?:5000(?: series)?|50 series)\b", "geforce50family", key)
        if key in self.by_name:
            return self.by_name[key].copy()
        words = key.split()
        family_query = "geforce50family" in words
        if family_query:
            words.remove("geforce50family")
        matches = []
        for node in self.root.traverse():
            if not node.data:
                continue
            if family_query and not node.data.context.startswith("GeForce RTX 50 Series"):
                continue
            fields = normalize(" ".join((node.name, node.data.platform, node.data.category)))
            if all(word in fields for word in words):
                matches.append(node)
        return matches

    @classmethod
    def load(cls, path):
        payload = json.loads(path.read_text(encoding="utf-8"))
        if isinstance(payload, dict):
            if payload.get("catalog_version") != 2:
                raise ValueError("Unsupported saved catalog version.")
            return cls(Part(**r) for r in payload["parts"])

        # Version 1 stored a plain list. Import only newly released catalog
        # entries so previously deleted seed parts stay deleted.
        catalog = cls(Part(**r) for r in payload)
        for record in json.loads(EXPANSION.read_text(encoding="utf-8")):
            part = Part(**record)
            existing = catalog.by_name.get(normalize(part.name), [])
            if not any(node.data.platform == part.platform for node in existing):
                catalog.insert(part)
        return catalog

    def save(self, path):
        records = [asdict(n.data) for n in self.root.traverse() if n.data]
        with NamedTemporaryFile(dir=path.parent, delete=False) as stream:
            temp = Path(stream.name)
        try:
            temp.write_text(json.dumps({"catalog_version": 2, "parts": records}, indent=2, ensure_ascii=False), encoding="utf-8")
            temp.replace(path)
        finally:
            temp.unlink(missing_ok=True)
