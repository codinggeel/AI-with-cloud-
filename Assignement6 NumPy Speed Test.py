import time
import numpy as np

# Create data
n = 1000000

# Python list
start = time.time()
py_list = [i for i in range(n)]
py_result = [x * 2 for x in py_list]
end = time.time()
print("Python list time:", end - start)

# NumPy array
start = time.time()
np_array = np.arange(n)
np_result = np_array * 2
end = time.time()
print("NumPy array time:", end - start)