"""Scikit-learn: machine-learning tools.
Use case: training and evaluating traditional ML models.
Install: pip install scikit-learn
"""
from sklearn.linear_model import LinearRegression

# Predict a score from hours studied (small demonstration dataset).
X = [[1], [2], [3], [4], [5]]
y = [35, 45, 55, 65, 75]
model = LinearRegression().fit(X, y)
print("Predicted score for 6 study hours:", round(model.predict([[6]])[0], 2))
