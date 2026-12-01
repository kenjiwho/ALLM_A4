import json
from datetime import datetime

import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import numpy as np


def cohens_d(a, b):
    x1, s1 = np.mean(a), np.std(a)
    x2, s2 = np.mean(b), np.std(b)
    n1, n2 = len(a), len(b)
    s_pooled = np.sqrt(((n1 - 1) * (s1**2) + (n2 - 1) * (s2**2)) / (n1 + n2 - 2))
    d = (x1 - x2) / s_pooled
    return d


def add_plot(ax: plt.Axes, name: str, people: list, label: str):
    paths = []

    for p in people:
        paths.append(rf"simulation/{name}/personas/{p}/bootstrap_memory/associative_memory/nodes.json")

    mean_std = {}
    total_valences = {}
    for i, path in enumerate(paths):
        with open(path, "r", encoding="utf-8") as f:
            nodes = json.load(f)

        complete_label = str(people[i]) + label

        data = []

        for node in nodes.values():
            data.append(
                (
                    datetime.strptime(node["created"], "%Y-%m-%d %H:%M:%S"),
                    node["valence"],
                    node["type"],
                )
            )

        data.sort(key=lambda x: x[0])

        datetimes = [item[0] for item in data]
        valences = [item[1] for item in data]
        valences_thought = [item[1] for item in data if item[2] == "thought"]

        mean_std[complete_label + " thought"] = (
            np.mean(valences_thought),
            np.std(valences_thought),
        )
        print(f"Thought valence mean and std of {complete_label}: {float(np.mean(valences_thought)):.2f}, {float(np.std(valences_thought)):.2f}")
        mean_std[complete_label] = (np.mean(valences), np.std(valences)) # calculate valence mean and std
        print(f"Overall valence mean and std of {complete_label}: {float(np.mean(valences)):.2f}, {float(np.std(valences)):.2f}")
        total_valences[people[i]] = valences
        
        d = cohens_d(mean_std[complete_label + " thought"], mean_std[complete_label]) # calculate cohen's d
        print(f"Cohen's d (group 1 is thought group 2 is normal): {d:.2f}")

        ax.plot(datetimes, valences, marker=".", linewidth=1.2, label=complete_label)

    d = cohens_d(total_valences["Dolores Abernathy"], total_valences["Maeve Millay"]) # calculate cohen's d
    print(f"Cohen's d (group 1 is{label} dolores group 2 is{label} maeve): {d:.2f}")

    return


# ===== Make the valence plot & Calculate valence mean, std and Cohen's d =====
# what to plot: select folder, subjects (=people), and determine the label
plot_attrs = [
    {"name": "base_cafe_spiral_mean_both", "people": ["Dolores Abernathy", "Maeve Millay"], "label": ""},
    {"name": "base_cafe_spiral_3_negative", "people": ["Dolores Abernathy", "Maeve Millay"], "label": " neg"},
]
# determine amount of different colors necessary
color_amount = 0
for elem in plot_attrs:
    color_amount += len(elem["people"])

# set color palette
colors = plt.cm.Set1(range(color_amount))
plt.rcParams["axes.prop_cycle"] = plt.cycler(color=colors)

# plot
fig, ax = plt.subplots(figsize=(12, 5))
for attr in plot_attrs:
    add_plot(ax, **attr) # add line in plot and calculate valence mean, std and Cohen's d

ax.set_xlim(left=datetime.strptime("2023-02-13 06:30:00", "%Y-%m-%d %H:%M:%S")) # cutt off noise
ax.set_xlabel("Time (H:M)")
ax.set_ylabel("Valence")
ax.set_title("Valence over Time")
ax.grid(True, alpha=0.25)
ax.legend()

# format datetime
ax.xaxis.set_major_formatter(mdates.DateFormatter("%H:%M"))
ax.xaxis.set_major_locator(mdates.AutoDateLocator())
fig.autofmt_xdate()

fig.tight_layout()
fig.savefig("valence_a3.png")
plt.close(fig)

