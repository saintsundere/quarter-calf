import math
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse, Polygon, Circle, Rectangle, PathPatch, Arc
from matplotlib.path import Path

SKY, WATER, WATER2 = "#efe3d0", "#4b8f8c", "#3c7b79"
MUD, ISLAND, CREAM = "#8a6a45", "#3d5a44", "#fbf6ea"
INK, ORANGE, GOLD, HERON = "#22302f", "#e08a2e", "#e8b93c", "#8ea3ad"

fig = plt.figure(figsize=(12, 9), dpi=100)
ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 12); ax.set_ylim(0, 9); ax.axis("off")
ax.add_patch(Rectangle((0, 0), 12, 9, color=SKY))
ax.add_patch(Rectangle((0, 0), 12, 4.6, color=WATER))
for y, x0, w in [(4.2, 0.6, 2.2), (3.9, 7.4, 1.6), (3.3, 0.9, 1.4), (2.2, 8.9, 2.0), (1.3, 1.4, 2.6), (0.8, 6.8, 1.8)]:
    ax.plot([x0, x0 + w], [y, y], color=WATER2, lw=3, solid_capstyle="round")

# the island and the heron, shoulders up, like a man waiting outside a shop
ax.add_patch(Ellipse((9.9, 4.55), 3.4, 1.1, color=ISLAND))
hx, hy = 10.2, 5.05
ax.plot([hx - 0.08, hx - 0.10], [hy, hy + 0.95], color=INK, lw=2.5)
ax.plot([hx + 0.10, hx + 0.08], [hy, hy + 0.95], color=INK, lw=2.5)
ax.add_patch(Ellipse((hx, hy + 1.35), 0.62, 0.95, angle=12, color=HERON))
ax.add_patch(Ellipse((hx + 0.05, hy + 1.72), 0.80, 0.42, color=HERON))          # the shoulders
ax.add_patch(Circle((hx - 0.20, hy + 1.98), 0.17, color=HERON))
ax.add_patch(Polygon([(hx - 0.33, hy + 2.03), (hx - 0.98, hy + 1.86), (hx - 0.33, hy + 1.92)], color=ORANGE))
ax.add_patch(Circle((hx - 0.25, hy + 2.02), 0.03, color=INK))
ax.plot([hx - 0.10, hx + 0.22], [hy + 2.12, hy + 2.22], color=INK, lw=2)            # crest

# the jetty, and the boy with the megaphone
ax.add_patch(Rectangle((0, 4.45), 1.9, 0.18, color="#6b5136"))
for x in (0.35, 1.0, 1.65):
    ax.add_patch(Rectangle((x, 3.75), 0.10, 0.75, color="#6b5136"))
bx, by = 1.25, 4.63
ax.plot([bx, bx], [by, by + 0.75], color=INK, lw=4)
ax.plot([bx, bx - 0.14], [by, by - 0.0], color=INK, lw=4)
ax.add_patch(Circle((bx, by + 0.93), 0.16, color=INK))
ax.plot([bx, bx + 0.30], [by + 0.60, by + 0.78], color=INK, lw=3)
ax.add_patch(Polygon([(bx + 0.28, by + 0.72), (bx + 0.72, by + 0.98), (bx + 0.72, by + 0.60)], color=ORANGE))
for r in (0.25, 0.42, 0.59):
    ax.add_patch(Arc((bx + 0.75, by + 0.79), r * 2, r * 2, theta1=-35, theta2=35, color=INK, lw=1.5))

# the mud, and the swan on it
ax.add_patch(Ellipse((5.2, 2.55), 5.2, 0.85, color=MUD))
ax.add_patch(Ellipse((5.2, 2.62), 4.4, 0.45, color="#765839"))
sx, sy = 5.1, 3.25
ax.add_patch(Ellipse((sx, sy), 3.5, 1.35, color=CREAM))                         # hull
ax.add_patch(Polygon([(sx - 1.55, sy + 0.25), (sx - 2.25, sy + 0.95), (sx - 1.30, sy + 0.55)], color=CREAM))  # tail
ax.add_patch(Ellipse((sx - 0.15, sy + 0.30), 2.0, 0.75, color="#f1e9d6"))        # wing
verts = [(sx + 1.35, sy + 0.35), (sx + 2.05, sy + 0.9), (sx + 1.15, sy + 1.9), (sx + 1.75, sy + 2.45)]
ax.add_patch(PathPatch(Path(verts, [Path.MOVETO, Path.CURVE4, Path.CURVE4, Path.CURVE4]),
                       fc="none", ec=CREAM, lw=26, capstyle="round"))
ax.add_patch(Circle((sx + 1.82, sy + 2.50), 0.27, color=CREAM))
ax.add_patch(Polygon([(sx + 2.02, sy + 2.60), (sx + 2.62, sy + 2.36), (sx + 2.02, sy + 2.36)], color=ORANGE))
ax.add_patch(Circle((sx + 1.92, sy + 2.57), 0.04, color=INK))
ax.text(sx - 0.15, sy - 0.22, "14", fontsize=34, fontweight="bold", color=INK, ha="center", va="center", family="DejaVu Serif")

# Raymond, who is not pedalling, and Pauline, with her arm out over the side
rx, ry = sx - 0.55, sy + 0.72
ax.add_patch(Ellipse((rx, ry + 0.15), 0.55, 0.70, color="#5b6b7a"))
ax.add_patch(Circle((rx, ry + 0.68), 0.20, color="#e7c9a9"))
ax.plot([rx - 0.22, rx - 0.22], [ry + 0.15, ry - 0.12], color="#5b6b7a", lw=7, solid_capstyle="round")   # arms folded, more or less
ax.plot([rx - 0.22, rx + 0.18], [ry + 0.02, ry + 0.06], color="#5b6b7a", lw=7, solid_capstyle="round")
px, py = sx + 0.30, sy + 0.72
ax.add_patch(Ellipse((px, py + 0.15), 0.50, 0.66, color="#9a4b55"))
ax.add_patch(Circle((px, py + 0.66), 0.19, color="#e7c9a9"))
ax.add_patch(Ellipse((px, py + 0.80), 0.40, 0.18, color="#b9b2a6"))             # her hair, set
ax.plot([px + 0.15, px + 0.78, px + 1.05], [py + 0.30, py + 0.22, py - 0.02], color="#9a4b55", lw=7,
        solid_capstyle="round", solid_joinstyle="round")                         # the arm, out
ax.add_patch(Circle((px + 1.08, py - 0.07), 0.07, color="#e7c9a9"))             # the hand, open
ax.add_patch(Rectangle((px - 0.42, py - 0.12), 0.30, 0.24, color="#2e2a2a"))    # the handbag, on her knee

# the watch, on its way, and the ring it will make
wx, wy = sx + 1.55, sy - 0.62
ax.plot([wx, wx], [wy + 0.60, wy + 0.86], color=GOLD, lw=1.2, linestyle=(0, (2, 3)))
ax.add_patch(Rectangle((wx - 0.035, wy - 0.16), 0.07, 0.32, color=GOLD))
ax.add_patch(Circle((wx, wy), 0.10, color=GOLD)); ax.add_patch(Circle((wx, wy), 0.065, color=CREAM))
ax.plot([wx, wx], [wy, wy + 0.045], color=INK, lw=1); ax.plot([wx, wx + 0.035], [wy, wy], color=INK, lw=1)
for w, h in ((0.55, 0.12), (0.95, 0.22), (1.40, 0.32)):
    ax.add_patch(Ellipse((wx, wy - 0.72), w, h, fc="none", ec=CREAM, lw=1.6))

ax.text(6.0, 0.42, "number fourteen, a heron, and no idea what time it is", fontsize=17, style="italic",
        color=CREAM, ha="center", family="DejaVu Serif")
ax.text(11.6, 0.18, "G.S.", fontsize=11, color=CREAM, ha="right", family="DejaVu Serif")
fig.savefig("swan.png", dpi=100)
