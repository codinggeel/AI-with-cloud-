from sklearn.linear_model import LinearRegression
import numpy as np

# Data (size in sqft vs price)
X = np.array([[500], [1000], [1500], [2000], [2500]])
y = np.array([100000, 200000, 300000, 400000, 500000])

# Train model
model = LinearRegression()
model.fit(X, y)

# Predict new price
new_size = np.array([[1800]])
predicted_price = model.predict(new_size)

print("Predicted Price:", predicted_price[0])