"""Launch the offline computer parts catalog."""
import tkinter as tk
from tkinter import ttk, messagebox
from tkinter.scrolledtext import ScrolledText
import webbrowser
from catalog import Catalog, Part, SEED, WORKING, PLATFORMS


class CatalogWindow:
    def __init__(self, root, catalog):
        self.root = root
        self.catalog = catalog
        self.nodes = {}
        self.selected = None
        root.title("Computer Parts Catalog")
        root.geometry("1020x650")
        root.minsize(700, 450)
        ttk.Style(root).configure("Treeview", rowheight=27)
        tk.Label(root, text="Computer parts catalog", anchor="w", padx=18, pady=12,
                 bg="#173c42", fg="white", font=("Segoe UI", 20, "bold")).pack(fill="x")
        bar = ttk.Frame(root, padding=10)
        bar.pack(fill="x")
        ttk.Label(bar, text="Search parts").pack(side="left", padx=5)
        self.query = tk.StringVar()
        entry = ttk.Entry(bar, textvariable=self.query)
        entry.pack(side="left", fill="x", expand=True)
        ttk.Button(bar, text="Clear", command=lambda: self.query.set("")).pack(side="left")
        ttk.Button(bar, text="Add part", command=self.add_part).pack(side="left")
        self.delete_button = ttk.Button(bar, text="Delete part", command=self.remove)
        self.delete_button.pack(side="left")
        pane = ttk.Panedwindow(root, orient="horizontal")
        pane.pack(fill="both", expand=True, padx=12)
        left, right = ttk.Frame(pane), ttk.Frame(pane)
        pane.add(left, weight=2)
        pane.add(right, weight=3)
        self.tree = ttk.Treeview(left, show="tree", selectmode="browse")
        self.tree.column("#0", width=360)
        scroll = ttk.Scrollbar(left, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scroll.set)
        scroll.pack(side="right", fill="y")
        self.tree.pack(fill="both", expand=True)
        self.detail = ScrolledText(right, wrap="word", padx=15, pady=14, font=("Segoe UI", 11))
        self.detail.pack(fill="both", expand=True)
        self.detail.tag_configure("title", font=("Segoe UI", 17, "bold"), spacing3=10)
        self.detail.tag_configure("label", foreground="#23645c", font=("Segoe UI", 10, "bold"))
        self.link = ttk.Button(right, text="Open manufacturer specifications", command=self.open_source)
        self.link.pack(anchor="w", pady=5)
        self.status = tk.StringVar()
        ttk.Label(root, textvariable=self.status, padding=8).pack(anchor="w")
        self.tree.bind("<<TreeviewSelect>>", lambda _: self.describe())
        self.query.trace_add("write", lambda *_: self.refresh())
        entry.bind("<Return>", lambda _: self.refresh())
        self.refresh()
        entry.focus_set()

    def refresh(self):
        query = self.query.get().strip()
        matches = self.catalog.search(query)
        visible = {a for n in matches for a in n.ancestors()}
        self.nodes.clear()
        self.tree.delete(*self.tree.get_children())
        ids = {}

        def draw(node, parent=""):
            if query and node not in visible:
                return
            item = self.tree.insert(parent, "end", text=node.name, open=bool(query) or not parent)
            ids[node] = item
            self.nodes[item] = node
            children = sorted(node.children, key=lambda c: c.name.casefold()) if parent else node.children
            for child in children:
                draw(child, item)

        draw(self.catalog.root)
        first = matches[0] if query and matches else self.catalog.root
        if first in ids:
            self.tree.selection_set(ids[first])
            self.tree.see(ids[first])
        self.status.set(f"{len(matches)} catalog entries" + (" match your search." if query else "."))
        self.describe()

    def describe(self):
        selected = self.tree.selection()
        self.selected = self.nodes.get(selected[0]) if selected else None
        node = self.selected
        part = node.data if node else None
        self.delete_button.state(["!disabled"] if part else ["disabled"])
        self.link.state(["!disabled"] if part and part.source.startswith(("https://","http://")) else ["disabled"])
        box = self.detail
        box.config(state="normal")
        box.delete("1.0", "end")
        if node:
            box.insert("end", node.path() + "\n\n")
            box.insert("end", node.name + "\n", "title")
            if part:
                for label, value in (*part.specs.items(), ("Context", part.context), ("Source", part.source)):
                    if value:
                        box.insert("end", label + "   ", "label")
                        box.insert("end", value + "\n\n")
            else:
                count = sum(1 for n in node.traverse() if n.data)
                box.insert("end", f"{count} parts in this branch.\n\nExpand a branch or search for i9, Ryzen, or RTX 5060.")
        else:
            box.insert("end", "No matching parts\n", "title")
            box.insert("end", "Try a shorter model name or a category such as SSD.")
        box.config(state="disabled")
        box.yview_moveto(0)

    def open_source(self):
        if self.selected and self.selected.data:
            url = self.selected.data.source
            if url.startswith(("https://", "http://")):
                webbrowser.open(url)

    def commit(self, change):
        candidate = Catalog(n.data for n in self.catalog.root.traverse() if n.data)
        change(candidate)
        candidate.save(WORKING)
        self.catalog = candidate
        self.refresh()

    def remove(self):
        if not self.selected or not self.selected.data:
            return
        part = self.selected.data
        if messagebox.askyesno("Delete part", f"Remove {part.name} from {part.platform}?"):
            def delete(candidate):
                node = next(n for n in candidate.search(part.name) if n.data.platform == part.platform)
                candidate.delete(node)
            try:
                self.commit(delete)
            except (ValueError, OSError) as exc:
                messagebox.showerror("Delete failed", str(exc))

    def add_part(self):
        dialog = tk.Toplevel(self.root)
        dialog.title("Add part")
        dialog.transient(self.root)
        widgets = {}
        for row, label in enumerate(("Platform", "Category", "Part name", "Context", "Source URL")):
            ttk.Label(dialog, text=label).grid(row=row, column=0, padx=8, pady=4, sticky="w")
            if label == "Platform":
                widget = ttk.Combobox(dialog, values=PLATFORMS, state="readonly")
                widget.current(0)
            elif label == "Category":
                widget = ttk.Combobox(dialog, values=sorted({n.data.category for n in self.catalog.search("")}))
            else:
                widget = ttk.Entry(dialog, width=42)
            widgets[label] = widget
            widget.grid(row=row, column=1, padx=8, pady=4, sticky="ew")
        ttk.Label(dialog, text="Specifications (one Label = Value per line)").grid(row=5, columnspan=2)
        stats = tk.Text(dialog, width=52, height=7)
        stats.grid(row=6, columnspan=2, padx=8, pady=4)

        def submit():
            try:
                specs = {}
                for line in stats.get("1.0", "end").strip().splitlines():
                    label, sep, value = line.partition("=")
                    if not sep or label.strip() in specs:
                        raise ValueError("Use one unique Label = Value per line.")
                    specs[label.strip()] = value.strip()
                values = {k:w.get().strip() for k,w in widgets.items()}
                part = Part(values["Platform"], values["Category"], values["Part name"],
                            specs, values["Source URL"], values["Context"])
                self.commit(lambda c: c.insert(part))
                self.query.set(part.name)
                dialog.destroy()
            except (ValueError, OSError) as exc:
                messagebox.showerror("Could not add part", str(exc), parent=dialog)

        ttk.Button(dialog, text="Save part", command=submit).grid(row=7, column=1, pady=8, sticky="e")
        dialog.grab_set()
        widgets["Part name"].focus_set()


if __name__ == "__main__":
    root = tk.Tk()
    try:
        app = CatalogWindow(root, Catalog.load(WORKING if WORKING.exists() else SEED))
    except (ValueError, OSError, TypeError) as exc:
        root.withdraw()
        messagebox.showerror("Could not load catalog", str(exc))
        root.destroy()
    else:
        root.mainloop()
