import json
from datetime import datetime
import numpy as np

import matplotlib.dates as mdates
import matplotlib.pyplot as plt


def add_plot(ax: plt.Axes, name: str, label: str):
    paths =[rf"simulation\{name}\personas\Dolores Abernathy\bootstrap_memory\associative_memory\nodes.json", rf"simulation\{name}\personas\Maeve Millay\bootstrap_memory\associative_memory\nodes.json"]
    people = ["Dolores Abernathy", "Maeve Millay"]

    mean_std={}
    for i , path in enumerate(paths):
        with open(path, "r", encoding="utf-8") as f:
            nodes = json.load(f)

        label = str(people[i])+label
        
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

        mean_std[label+" thought"] = (np.mean(valences_thought), np.std(valences_thought))
        mean_std[label]= (np.mean(valences), np.std(valences))
        print(f"Mean, std:\n{mean_std}")

        x1, s1 = mean_std[label+" thought"]
        x2, s2 = mean_std[label]
        n1, n2 = len(valences_thought), len(valences)
        s_pooled = np.sqrt(((n1-1)*(s1**2) + (n2-1)*(s2**2))/(n1+n2-2))
        d = (x1 -x2)/s_pooled
        print(f"Cohen's d: (group 1 is thought group 2 is normal)\n{d}")

        ax.plot(datetimes, valences, marker=".", linewidth=1.2, label=label)

    print(mean_std)
    return

#===== Make the valence plot =====
# what to plot
plot_attrs = [
    {"name": "base_cafe_spiral_mean_both", "label": ""},
    {"name": "base_cafe_spiral_3_negative", "label": " neg"},
]
# set color palette
colors = plt.cm.Set1(range(len(plot_attrs)))
plt.rcParams["axes.prop_cycle"] = plt.cycler(color=colors)

# plot
fig, ax = plt.subplots(figsize=(12, 5))
for attr in plot_attrs:
    add_plot(ax, **attr)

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

# ===== Compute mean and std valence for each agent =====
