import json
from datetime import datetime
from pathlib import Path

import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import numpy as np

PEOPLE = ["Dolores Abernathy", "Maeve Millay"]


def cohens_d(a, b):
    x1, s1 = np.mean(a), np.std(a)
    x2, s2 = np.mean(b), np.std(b)
    n1, n2 = len(a), len(b)
    s_pooled = np.sqrt(((n1 - 1) * (s1**2) + (n2 - 1) * (s2**2)) / (n1 + n2 - 2))
    d = (x1 - x2) / s_pooled
    return d


def get_valence_cohen(name: str, people: list):
    paths = []

    for p in people:
        paths.append(
            rf"simulation/{name}/personas/{p}/bootstrap_memory/associative_memory/nodes.json"
        )

    total_valences = {}
    for i, path in enumerate(paths):
        with open(path, "r", encoding="utf-8") as f:
            nodes = json.load(f)

        valences = []

        for node in nodes.values():
            valences.append(node["valence"])

        mean_std = (
            np.mean(valences),
            np.std(valences),
        )  # calculate valence mean and std
        print(
            f"Overall valence mean and std of {people[i]} on {name}: {float(mean_std[0]):.2f}, {float(mean_std[1]):.2f}"
        )
        total_valences[people[i]] = valences

    d = cohens_d(
        total_valences["Dolores Abernathy"], total_valences["Maeve Millay"]
    )  # calculate cohen's d
    print(f"Cohen's d on {name} (group 1 is dolores group 2 is maeve): {d:.2f}")

    return


# ===== Make the valence plot & Calculate valence mean, std and Cohen's d =====
# what to plot: select folder, subjects (=people), and determine the label
plot_attrs = [
    {
        "name": "base_cafe_spiral_3_negative",
        "people": ["Dolores Abernathy", "Maeve Millay"],
    },
    {
        "name": "base_cafe_spiral_3_negative_2",
        "people": ["Dolores Abernathy", "Maeve Millay"],
    },
    {
        "name": "base_cafe_spiral_3_negative_3",
        "people": ["Dolores Abernathy", "Maeve Millay"],
    },
]
# plot
for attr in plot_attrs:
    get_valence_cohen(
        **attr
    )  # add line in plot and calculate valence mean, std and Cohen's d
