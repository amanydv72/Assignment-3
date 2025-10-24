import pandas as pd

# Read the file, skipping comment lines starting with '#'
edges = pd.read_csv(
    'wiki-Vote.txt',
    comment='#',          # skip all lines starting with '#'
    sep=r'\s+',           # split on any whitespace (space or tab)
    names=['src', 'dst'], # assign column names
    engine='python'       # allows regex separator
)

# Save clean edges.csv
edges.to_csv('edges.csv', index=False)

# Extract unique node IDs from both columns
nodes = pd.DataFrame({'id': pd.unique(edges[['src', 'dst']].values.ravel('K'))})

# Sort the node IDs for consistency
nodes = nodes.sort_values('id').reset_index(drop=True)

# Save clean nodes.csv
nodes.to_csv('nodes.csv', index=False)

print("✅ edges.csv and nodes.csv created successfully!")
print(f"Edges: {len(edges)}")
print(f"Nodes: {len(nodes)}")
