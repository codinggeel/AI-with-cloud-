import numpy as np
from sklearn.cluster import KMeans
data = np.array([
    [15, 39],
    [16, 81],
    [17, 6],
    [18, 77],
    [19, 40],
    [20, 76]
])
kmeans = KMeans(n_clusters=2, random_state=0)
kmeans.fit(data)

print("Customer Groups:", kmeans.labels_)