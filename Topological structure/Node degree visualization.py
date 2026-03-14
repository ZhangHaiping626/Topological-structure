# Node Degree Visualization of Ecological Networks
# =============================================================================
# Study area: Tibetan Plateau
# Description: This script visualizes the degree distribution of ecological network nodes. Node colors are mapped to degree values using a coolwarm colormap. A custom legend displays the proportion of nodes for each degree value.
# Dependencies: networkx, geopandas, matplotlib
# Usage: Set the input file paths in the "User Settings" section below, then run the script.
# =============================================================================

import networkx as nx
import geopandas as gpd
import matplotlib.pyplot as plt
import matplotlib.cm as cm
from collections import Counter
from matplotlib.lines import Line2D

# Set font
plt.rcParams['font.family'] = 'Times New Roman'

# =============================================================================
# User Settings — Please modify the paths below before running
# =============================================================================

# Path to the node shapefile
nodes_file = "your/path/to/nodes.shp"

# Path to the edge shapefile
edges_file = "your/path/to/edges.shp"

# Output file path for saving the figure
output_path = "your/path/to/output/figure.tif"

# =============================================================================
# Step 1: Load data
# =============================================================================

# Read node and edge shapefiles
nodes_gdf = gpd.read_file(nodes_file)
edges_gdf = gpd.read_file(edges_file)

# Build undirected graph
G = nx.Graph()

# Add nodes (Note: Replace 'id_2' with the actual unique ID field name )
for idx, node in nodes.iterrows():
    G.add_node(node['id_2'], pos=(node.geometry.x, node.geometry.y))

# # Add edges (From_Core = starting node ID column, To_Core = ending node ID column, CW_Dist = edge weight column)
for idx, edge in edges.iterrows():
    G.add_edge(edge['From_Core'], edge['To_Core'], length=edge.geometry.length)

# =============================================================================
# Step 2: Calculate node degree and color mapping
# =============================================================================

# Calculate node degree
degree_dict = dict(G.degree())

# Color mapping based on degree values
norm = plt.Normalize(min(degree_dict.values()), max(degree_dict.values()))
cmap = plt.colormaps['coolwarm']

# Node colors
node_colors = [cmap(norm(degree_dict[node])) for node in G.nodes()]

# Calculate degree proportions for legend
degree_counts = Counter(degree_dict.values())
total_nodes = len(degree_dict)
degree_proportions = {degree: count / total_nodes * 100 for degree, count in degree_counts.items()}

# =============================================================================
# Step 3: Set node positions
# =============================================================================

# Generate layout using spring layout with fixed random seed for reproducibility
positions = nx.spring_layout(G, seed=42, k=0.1)

# =============================================================================
# Step 4: Plot network
# =============================================================================

fig, ax = plt.subplots(figsize=(10, 8))
nx.draw_networkx_edges(G, positions, alpha=0.5, width=1.0, edge_color='gray', ax=ax)
nx.draw_networkx_nodes(G, positions, node_size=500, node_color=node_colors, alpha=0.7, ax=ax)
nx.draw_networkx_labels(
    G,
    positions,
    font_size=15,
    font_color='black',
    font_family='Times New Roman', 
    ax=ax
)

# =============================================================================
# Step 5: Custom legend
# =============================================================================

legend_labels = [
    Line2D([0], [0], marker='o', color='w', markerfacecolor=cmap(norm(degree)), markersize=14,
           label=f"Degree {degree} ({degree_proportions.get(degree, 0):.2f}%)")
    for degree in sorted(degree_proportions)
]

legend = ax.legend(
    handles=legend_labels,
    loc='lower right',
    bbox_to_anchor=(0.96, -0.01),  
    ncol=1, 
    title="Legend",
    fontsize=15,
    frameon=False,
    columnspacing=0.3,
    handlelength=1,
    handletextpad=0.3,  
    labelspacing=0.3
)

# Legend title style
legend.get_title().set_fontsize(15)
legend.get_title().set_fontweight('bold')
legend._legend_box.align = "left"  

# =============================================================================
# Step 6: Save and display figure
# =============================================================================

plt.savefig(output_path, format='tiff', dpi=300, bbox_inches='tight', pad_inches=0.1)
plt.show()
