import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

t1 = pd.read_csv("train.csv")
t2 = pd.read_csv("test.csv")

x = t1["x"].values.reshape(-1, 1)
t = t2["t"].values.reshape(-1, 1)

x_t = t1["x"].values.reshape(-1, 1)
t_t = t2["t"].values.reshape(-1, 1)

# training
degree = 1
powers = np.arange(degree + 1)

M= x ** powers
M[:, 0] = 1

pseudo_inverse = np.linalg.inv(M.T @ M) @ M.T
w = pseudo_inverse @ t

y_train = M @ w

mse_t1 = 0.5 * np.mean((y_train - t) ** 2)
rmse_t1 = np.sqrt(mse_t1)

print("Polynomial Degree:", degree)
print("Optimal Weight Vector w:\n", w)
print("Training MSE:", mse_t1)
print("Training RMSE:", rmse_t1)

# testing
M_test = x_t ** powers
M_test[:, 0] = 1

y_test = M_test @ w

mse_t2 = 0.5 * np.mean((y_test - t_t) ** 2)
rmse_t2 = np.sqrt(mse_t2)

print("\nTesting MSE:", mse_t2)
print("Testing RMSE:", rmse_t2)

# plotting
plt.scatter(x, t, label="Training Data")
plt.scatter(x_t, t_t, color="purple", label="Testing Data")

x_plot = np.linspace(x.min(), x.max(), 200).reshape(-1, 1)
M_plot = x_plot ** powers
M_plot[:, 0] = 1
y_plot = M_plot @ w

plt.plot(x_plot, y_plot, color="red", label="Regression Line")

plt.xlabel("x")
plt.ylabel("t")
plt.title("Linear / Polynomial Regression ")
plt.legend()
plt.show()