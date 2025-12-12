import os
import networkx as nx
import matplotlib.pyplot as plt
from collections import deque

MAX_REDS = 4
MAX_BLUES = 6

class State:
    def __init__(self, sid, red_chain, blue_counts, current_index):
        self.sid = sid
        self.red_chain = red_chain
        self.blue_counts = blue_counts
        self.current_index = current_index

    def key(self):
        return (tuple(self.red_chain), tuple(self.blue_counts), self.current_index)

def build_tree():
    tree = nx.DiGraph()
    catalogue = {}
    sid_counter = 0

    def newsid():
        nonlocal sid_counter
        s = f"S{sid_counter}"
        sid_counter += 1
        return s

    root = State(newsid(), ["R0"], [2], 0)
    tree.add_node(root.sid, reds=len(root.red_chain), blues=list(root.blue_counts), current=root.current_index)
    catalogue[root.sid] = root

    q = deque([root])

    while q:
        s = q.popleft()
        reds = len(s.red_chain)
        cur_b = s.blue_counts[s.current_index]

        if reds >= MAX_REDS:
            continue

        if cur_b < MAX_BLUES:
            left_sid = newsid()
            left_blue_counts = s.blue_counts.copy()
            left_blue_counts[s.current_index] += 1
            left_state = State(left_sid, s.red_chain.copy(), left_blue_counts, s.current_index)
            tree.add_node(left_sid, reds=len(left_state.red_chain), blues=list(left_state.blue_counts), current=left_state.current_index)
            tree.add_edge(s.sid, left_sid, branch="blue")
            catalogue[left_sid] = left_state
            q.append(left_state)

        if reds < MAX_REDS:
            right_sid = newsid()
            new_red_name = f"R{reds}"
            right_red_chain = s.red_chain.copy() + [new_red_name]
            right_blue_counts = s.blue_counts.copy() + [0]
            right_current_index = len(right_red_chain) - 1
            right_state = State(right_sid, right_red_chain, right_blue_counts, right_current_index)
            tree.add_node(right_sid, reds=len(right_state.red_chain), blues=list(right_state.blue_counts), current=right_state.current_index)
            tree.add_edge(s.sid, right_sid, branch="red")
            catalogue[right_sid] = right_state
            q.append(right_state)

    return tree, catalogue

def sort_tree_edges(tree):
    for node in tree.nodes:
        children = list(tree.successors(node))
        if len(children) == 2:
            left, right = sorted(children, key=lambda c: tree.edges[node, c]["branch"])
            tree.remove_edge(node, children[0])
            tree.remove_edge(node, children[1])
            tree.add_edge(node, left, branch="blue")
            tree.add_edge(node, right, branch="red")

def export_graphs(catalogue):
    os.makedirs("catalogue_graphes", exist_ok=True)
    for idx, (sid, st) in enumerate(catalogue.items()):
        G = nx.Graph()
        for i, rname in enumerate(st.red_chain):
            G.add_node(rname, color="red")
            if i > 0:
                G.add_edge(st.red_chain[i-1], rname)
        for i, bcount in enumerate(st.blue_counts):
            for j in range(bcount):
                bname = f"B{i}_{j}"
                G.add_node(bname, color="blue")
                G.add_edge(st.red_chain[i], bname)
        nx.write_graphml(G, f"catalogue_graphes/butterfly_{idx:03d}.graphml")

def render_tree(tree):
    os.makedirs("tree_output", exist_ok=True)
    sort_tree_edges(tree)
    try:
        pos = nx.nx_agraph.graphviz_layout(tree, prog="dot")
    except:
        pos = nx.spring_layout(tree, seed=42)

    plt.figure(figsize=(14, 10))
    nx.draw(tree, pos, with_labels=True, node_color="lightblue", edge_color="gray", node_size=800, font_size=8)
    edge_labels = nx.get_edge_attributes(tree, "branch")
    nx.draw_networkx_edge_labels(tree, pos, edge_labels=edge_labels, font_color="red", font_size=8)
    plt.title("Body-chain growth tree (binaire, canonique)")
    plt.tight_layout()
    plt.savefig("tree_output/body_chain_tree.png", dpi=300)
    plt.close()

if __name__ == "__main__":
    tree, catalogue = build_tree()
    render_tree(tree)
    export_graphs(catalogue)
    print(f"✅ Tree built: {len(tree.nodes())} states, {len(tree.edges())} transitions.")
    print(f"✅ Exported {len(catalogue)} creatures (GraphML) to catalogue_graphes/")
