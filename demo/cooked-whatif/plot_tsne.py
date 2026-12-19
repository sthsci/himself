"""Render the atlas's saved coordinates; no embedding is recomputed.

Run with Python and matplotlib installed. Source and snapshot date are in
tsne.json. Data sources, methods and credits: https://github.com/sthsci/cooked-whatif
"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
data = json.loads((HERE / "tsne.json").read_text())
regions = [
    ("uk", "UK", "#0072B2"),
    ("eu", "EU", "#009E73"),
    ("us", "US", "#D55E00"),
    ("ca", "Canada", "#CC79A7"),
    ("anz", "Australia & NZ", "#A67C00"),
    ("ea", "East Asia", "#56B4E9"),
    ("sa", "South & SE Asia", "#665191"),
    ("me", "Middle East", "#666666"),
]
assert len(data["xy"]) == 2 * len(data["ids"])
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 12,
                     "svg.fonttype": "none", "svg.hashsalt": "university-tsne"})
fig, ax = plt.subplots(figsize=(10, 7.8), facecolor="#faf9f6")
ax.set_facecolor("#faf9f6")
for key, label, color in regions:
    indices = [i for i, uid in enumerate(data["ids"]) if uid.split(":")[0] == key]
    ax.scatter([data["xy"][2*i] for i in indices],
               [data["xy"][2*i+1] for i in indices],
               s=12, alpha=0.72, color=color, edgecolors="none", label=label)
ax.set_aspect("equal")
ax.margins(0.04)
ax.set_axis_off()
fig.suptitle("Universities in profile space", x=0.06, y=0.96,
             ha="left", fontsize=21, fontweight="bold", color="#222222")
fig.text(0.06, 0.91, f"t-SNE · {len(data['ids']):,} universities · 8 regions",
         color="#555555", fontsize=13)
ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.02), ncol=4,
          frameon=False, fontsize=10, markerscale=2, handletextpad=0.3,
          columnspacing=1.2)
fig.subplots_adjust(left=0.04, right=0.96, top=0.87, bottom=0.14)
fig.savefig(HERE / "tsne.svg", metadata={"Date": None})
fig.savefig(HERE / "tsne.png", dpi=180)
fig.savefig(HERE / "tsne.pdf", metadata={"CreationDate": None})
plt.close(fig)
