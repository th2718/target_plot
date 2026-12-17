#!/usr/bin/env python3

import matplotlib.pyplot as plt
from matplotlib.patches import Circle
import os


def plot_target_full_face(ax):
	face_colors = ["#ffffff","#ffffff","#000000","#000000","#00B4E4","#00B4E4","#F65058","#F65058","#FFE552","#FFE552"]

	for i,color in enumerate(face_colors):
		circle = Circle((0.0, 0.0), radius=1.0-0.1*i, facecolor=color, edgecolor="#000000" if color != "#000000" else "#ffffff", linewidth=0.5)
		ax.add_patch(circle)
		ax.plot([-0.025,0.025],[0.0,0.0], color="#000000", linewidth=0.5)
		ax.plot([0.0,0.0],[-0.025,0.025], color="#000000", linewidth=0.5)
		ax.set_aspect('equal')
		ax.set_xlim(-1.1, 1.1)
		ax.set_ylim(-1.1, 1.1)
		ax.axis("off")


def plot_target_vert_face(axes):
	face_colors = ["#00B4E4","#F65058","#F65058","#FFE552","#FFE552", "#FFE552"]

	for ax in axes:
		for i,color in enumerate(face_colors):
			a = 0.2*i if i < 5 else 0.9
			circle = Circle((0.0, 0.0), radius=1.0-a, facecolor=color, edgecolor="#000000", linewidth=0.5)
			ax.add_patch(circle)
			ax.plot([-0.025,0.025],[0.0,0.0], color="#000000", linewidth=0.5)
			ax.plot([0.0,0.0],[-0.025,0.025], color="#000000", linewidth=0.5)
			ax.set_aspect('equal')
			ax.set_xlim(-1.1, 1.1)
			ax.set_ylim(-1.1, 1.1)
			ax.axis("off")


def plot_shots(axes, a, b):
	for i, (x, y) in enumerate(zip(a,b)):
		circle = Circle((x, y), radius=0.02, facecolor="#333333", edgecolor="#333333", linewidth=0.5)
		axes[i%len(axes)].add_patch(circle)


os.environ["GSK_RENDERER"] = "cairo"
f = open("MyTargets_exported_data_2026_03_09_06_51_59.csv", "r")
x = []
y = []
next(f)

for line in f:
	a,b = map(lambda s: s.strip('"\n'), line.split(";")[-2:])
	x.append(float(a))
	y.append(float(b))

f.close()

fig, axes = plt.subplots(3, 1, figsize=(6, 8), layout="constrained")
plot_target_vert_face(axes)
plot_shots(axes, x[:30], y[:30])
plt.show()
