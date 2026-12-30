import joblib
import numpy as np
from sklearn.linear_model import LinearRegression

# Jeu de donnees simple : [stock_actuel, ventes_jour]
X = np.array([
    [100, 20],
    [200, 20],
    [150, 30],
    [300, 30],
    [120, 10],
    [240, 40],
    [90, 15],
    [400, 50],
])
y = np.array([x[0] / x[1] for x in X])

model = LinearRegression()
model.fit(X, y)

joblib.dump(model, "model.joblib")
print("Modele sauvegarde dans model.joblib")
