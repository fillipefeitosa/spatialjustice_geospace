# /// script
# dependencies = ['networkx', 'numpy', "matplotlib"]
# ///

# What do I need?
# R1: I need a way to create a grid
# R2: I need a way to connect those points in the grade
# R3: I want a way to display this representation (like a graph)

import networkx as nx
import matplotlib.pyplot as plt

# R1: Create a list to represent my grid
n, m = 4, 4
nodes = [(i, j) for i in range(n) for j in range(m)]

# print(nodes)

# Create a Graph Object using Networkx
G = nx.Graph()
weight = 1

# R2: Connect the points into the grid
# I will need to create Nodes and Edges
for i, j in nodes:
    G.add_node((i, j))
    # Connect it to the right neighboor
    if j < m - 1:
        G.add_edge((i, j), (i, j + 1), weight=weight)
    # Connect it to the bottom neighboor
    if i < n - 1:
        G.add_edge((i, j), (i + 1, j), weight=weight)

# print(G)

# I want to Know who is neighboor of who
weight_matrix = nx.to_numpy_array(G, nodelist=sorted(G.nodes()))
print("Adjacency OR Spatial Weights Matrix")
print(weight_matrix)

# I want o know adjacency by each node
nodes = sorted(G.nodes())
print("Neighboors by Node")
for u in nodes:
    nbrs = sorted(G.neighbors(u))
    print(f"{u} : {nbrs}")

# R3: I want to display a representation of the graph
# Let's have a nice grid layout

pos = {(i, j): (i, j) for i, j in G.nodes()}

# Draw :)
fig, ax = plt.subplots()
nx.draw(G, pos, ax=ax, with_labels=True, node_color="lightblue", node_size=800)
edge_labels = {(u, v): d["weight"] for u, v, d in G.edges(data=True)}
nx.draw_networkx_edge_labels(G, pos, ax=ax, edge_labels=edge_labels)
ax.set_title(f"{n}x{m} Equal-Weight Grid")
ax.set_axis_off()
plt.show()
