# Topological Centrality Analysis of Ecological Networks
# =============================================================================
# Study area: Tibetan Plateau
# Description: This script calculates four topological centrality measures of the network: degree centrality, betweenness centrality, closeness centrality, and eigenvector centrality. It also calculates the node degree. The calculation results are exported to a csv file for further analysis.
# Dependencies: networkx, geopandas, pandas, matplotlib
# Usage: Set the input file paths in the "User Settings" section below, then run the script.
# =============================================================================

import networkx as nx
import geopandas as gpd
import pandas as pd
import matplotlib.pyplot as plt

# =============================================================================
# User Settings — Please modify the paths below before running
# =============================================================================

# Path to the node shapefile
nodes_file = "your/path/to/nodes.shp"

# Path to the edge shapefile
edges_file = "your/path/to/edges.shp"

# Output path for saving centrality results as a CSV file
csv_file_path = "your/path/to/output/network_centrality.csv"

# =============================================================================
# Step 1: Load data
# =============================================================================

# Read node and edge shapefiles
nodes_gdf = gpd.read_file(nodes_file)
edges_gdf = gpd.read_file(edges_file)

# Build undirected graph
G = nx.Graph()

# Add nodes (Note: Replace 'id_2' with the actual unique ID field name )
for index, row in nodes_gdf.iterrows():
    G.add_node(row['id_2'], pos=(row.geometry.x, row.geometry.y)) 
    
# Add edges (From_Core = starting node ID column, To_Core = ending node ID column, CW_Dist = edge weight column)
for index, row in edges_gdf.iterrows():
    G.add_edge(row['From_Core'], row['To_Core'], weight=row['CW_Dist'])
    
# =============================================================================
# Step 2: Calculate topological centrality indicators
# =============================================================================

# Degree
degree = dict(G.degree())  

# Degree centrality
degree_centrality = nx.degree_centrality(G)

# Betweenness centrality
betweenness_centrality = nx.betweenness_centrality(G)

# Closeness centrality
closeness_centrality = nx.closeness_centrality(G)

# Eigenvector centrality
try:
    eigenvector_centrality = nx.eigenvector_centrality(G, max_iter=500)
except nx.PowerIterationFailedConvergence:
    print("Eigenvector centrality did not converge. Consider adjusting the network structure or using an alternative method.")
    eigenvector_centrality = {}

# =============================================================================
# Step 3: Export results to CSV
# =============================================================================

centrality_df = pd.DataFrame({
    'Node': list(degree.keys()),
    'Degree':list(degree.values()),
    'Degree Centrality': list(degree_centrality.values()),
    'Betweenness Centrality': list(betweenness_centrality.values()),
    'Closeness Centrality': list(closeness_centrality.values()),
    'Eigenvector Centrality': list(eigenvector_centrality.values())  
})

centrality_df.to_csv(csv_file_path, index=False)
print(f"All centrality values have been saved to: {csv_file_path}")

# =============================================================================
# Step 4: Visualize network (optional)
# =============================================================================

pos = nx.spring_layout(G)
plt.figure(figsize=(10, 8))
nx.draw(G, pos, with_labels=True, node_size=50, node_color='skyblue', font_size=8)
plt.title("Topological structure Visualization")
plt.show()

