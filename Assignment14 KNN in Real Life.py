import numpy as np
from sklearn.neighbors import NearestNeighbors
data = np.array([
    [5, 4, 0],  # User1
    [4, 5, 0],  # User2
    [0, 0, 5]   # User3
])
model = NearestNeighbors(n_neighbors=2)
model.fit(data)
distances, indices = model.kneighbors([data[0]])
print("Similar Users:", indices)