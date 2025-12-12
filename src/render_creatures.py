import os
import networkx as nx
import matplotlib.pyplot as plt

catalogue_dir = "catalogue_graphes"
files = sorted([f for f in os.listdir(catalogue_dir) if f.endswith(".graphml")])

for idx, f in enumerate(files):
    G = nx.read_graphml(os.path.join(catalogue_dir, f))
    colors = ["red" if G.nodes[n].get("color") == "red" else "blue" for n in G.nodes]
    pos = nx.spring_layout(G, seed=idx)
    plt.figure(figsize=(5, 5))
    nx.draw(G, pos, with_labels=True, node_color=colors, edge_color="black", node_size=600, font_size=8)
    plt.title(f"Creature {idx}", color="black")
    plt.axis("off")
    out_path = os.path.join(catalogue_dir, f.replace(".graphml", ".png"))
    plt.savefig(out_path, dpi=150)
    plt.close()

print(f"✅ Rendered {len(files)} creature PNGs in {catalogue_dir}/")
