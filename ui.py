import tkinter as tk
from tkinter import filedialog, messagebox
import math
from graphParser import loadGraphFromFile, parseGraph, buildAdjacencyList
from factory import getAlgorithmRunner


class GraphAlgorithmApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Graph Algorithm Tool")
        self.root.geometry("900x600")
        self.root.configure(bg="#f0f0f0")

        self.graphdata = None
        self.graphtype = None
        self.nodes = []
        self.edges = []
        self.adjacency = {}
        self.selectedalgorithm = tk.StringVar(value="Topological Sort")

        self.buildUI()

    def buildUI(self):
        bar = tk.Frame(self.root, bg="#ddd", pady=6, padx=8)
        bar.pack(fill="x")

        tk.Button(bar, text="Load JSON", command=self.loadfile, width=10).pack(side="left", padx=4)

        self.filelabel = tk.Label(bar, text="No file loaded", bg="#ddd", fg="gray")
        self.filelabel.pack(side="left", padx=6)

        tk.Label(bar, text="Algorithm:", bg="#ddd").pack(side="left", padx=(20, 4))
        for algo in ["Topological Sort", "Prim's Algorithm"]:
            tk.Radiobutton(bar, text=algo, variable=self.selectedalgorithm,
                           value=algo, bg="#ddd").pack(side="left", padx=2)

        tk.Button(bar, text="Run", command=self.runalgorithm,
                  bg="#4caf50", fg="white", width=6).pack(side="left", padx=(20, 4))
        tk.Button(bar, text="Clear", command=self.clear,
                  width=6).pack(side="left", padx=2)

        main = tk.Frame(self.root, bg="#f0f0f0")
        main.pack(fill="both", expand=True, padx=8, pady=8)

        canvasframe = tk.LabelFrame(main, text="Graph", bg="#f0f0f0")
        canvasframe.pack(side="left", fill="both", expand=True)
        self.canvas = tk.Canvas(canvasframe, bg="white")
        self.canvas.pack(fill="both", expand=True)

        outframe = tk.LabelFrame(main, text="Output", bg="#f0f0f0", width=260)
        outframe.pack(side="right", fill="y", padx=(8, 0))
        outframe.pack_propagate(False)

        self.output = tk.Text(outframe, font=("Courier New", 10), state="disabled",
                              bg="white", relief="flat", wrap="word")
        sb = tk.Scrollbar(outframe, command=self.output.yview)
        self.output.configure(yscrollcommand=sb.set)
        sb.pack(side="right", fill="y")
        self.output.pack(fill="both", expand=True)

    def nodepositions(self):
        self.canvas.update_idletasks()
        w = self.canvas.winfo_width() or 500
        h = self.canvas.winfo_height() or 400
        cx, cy = w / 2, h / 2
        r = min(w, h) * 0.36
        pos = {}
        for i, node in enumerate(self.nodes):
            angle = 2 * math.pi * i / len(self.nodes) - math.pi / 2
            pos[node] = (cx + r * math.cos(angle), cy + r * math.sin(angle))
        return pos

    def drawgraph(self, mstedges=None):
        self.canvas.delete("all")
        if not self.nodes:
            return

        pos = self.nodepositions()
        R = 18

        if mstedges is not None:
            edgestodraw = [(u, v, w, "#e74c3c", 2) for (u, v, w) in mstedges]
        else:
            edgestodraw = [
                (e[0], e[1], e[2] if len(e) == 3 else None, "#555", 1)
                for e in self.edges
            ]

        for u, v, weight, color, width in edgestodraw:
            x1, y1 = pos[u]
            x2, y2 = pos[v]
            dx, dy = x2 - x1, y2 - y1
            dist = math.hypot(dx, dy) or 1

            sx, sy = x1 + dx / dist * R, y1 + dy / dist * R
            ex, ey = x2 - dx / dist * R, y2 - dy / dist * R
            self.canvas.create_line(sx, sy, ex, ey, fill=color, width=width)

            if self.graphtype == "directed":
                self.drawarrow(sx, sy, ex, ey, color)

            if weight is not None:
                mx, my = (x1 + x2) / 2, (y1 + y2) / 2
                px, py = -dy / dist * 12, dx / dist * 12
                self.canvas.create_text(mx + px, my + py, text=str(weight),
                                        font=("Arial", 8, "bold"), fill=color)

        for node in self.nodes:
            x, y = pos[node]
            self.canvas.create_oval(x - R, y - R, x + R, y + R,
                                    fill="#3498db", outline="#1a6a9a", width=2)
            self.canvas.create_text(x, y, text=str(node),
                                    font=("Arial", 10, "bold"), fill="white")

    def drawarrow(self, x1, y1, x2, y2, color):
        size = 8
        dx, dy = x2 - x1, y2 - y1
        dist = math.hypot(dx, dy) or 1
        dx, dy = dx / dist, dy / dist
        ax = x2 - dx * size + dy * size * 0.5
        ay = y2 - dy * size - dx * size * 0.5
        bx = x2 - dx * size - dy * size * 0.5
        by = y2 - dy * size + dx * size * 0.5
        self.canvas.create_polygon(x2, y2, ax, ay, bx, by, fill=color, outline="")

    def loadfile(self):
        filepath = filedialog.askopenfilename(
            title="Open Graph JSON", filetypes=[("JSON", "*.json"), ("All", "*.*")])
        if not filepath:
            return
        try:
            raw = loadGraphFromFile(filepath)
            self.graphtype, self.nodes, self.edges = parseGraph(raw)
            self.adjacency = buildAdjacencyList(self.nodes, self.edges, self.graphtype)
            self.graphdata = raw

            name = filepath.replace("\\", "/").split("/")[-1]
            self.filelabel.configure(
                text=f"{name}  ({self.graphtype}, {len(self.nodes)} nodes, {len(self.edges)} edges)",
                fg="black")
            self.drawgraph()
            self.write(f"File:  {name}\n"
                       f"Type:  {self.graphtype}\n"
                       f"Nodes: {self.nodes}\n"
                       f"Edges: {self.edges}\n")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def runalgorithm(self):
        if not self.graphdata:
            messagebox.showwarning("No Graph", "Load a JSON file first.")
            return

        algo = self.selectedalgorithm.get()
        runner = getAlgorithmRunner(algo)

        result, error = runner(self.nodes, self.adjacency, self.graphtype)

        if error:
            self.write(f"\n[{algo}]\nERROR: {error}\n")
            return

        if algo == "Topological Sort":
            order = result
            self.write(f"\n[Topological Sort]\n"
                       f"Order: {','.join(str(n) for n in order)}\n"
                       f"Nodes processed: {len(order)}\n")
            self.drawgraph()

        elif algo == "Prim's Algorithm":
            mstedges, totalcost = result
            lines = [f"\n[Prim's MST]"]
            for u, v, w in mstedges:
                lines.append(f"  {u} --({w})-- {v}")
            lines.append(f"Total cost: {totalcost}")
            self.write("\n".join(lines) + "\n")
            self.drawgraph(mstedges=mstedges)

    def clear(self):
        self.canvas.delete("all")
        self.output.configure(state="normal")
        self.output.delete("1.0", "end")
        self.output.configure(state="disabled")
        self.filelabel.configure(text="No file loaded", fg="gray")
        self.graphdata = None
        self.nodes = []
        self.edges = []

    def write(self, text):
        self.output.configure(state="normal")
        self.output.insert("end", text)
        self.output.configure(state="disabled")
        self.output.see("end")


def launch():
    root = tk.Tk()
    GraphAlgorithmApp(root)
    root.mainloop()
