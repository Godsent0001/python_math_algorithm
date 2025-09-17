import numpy as np
import matplotlib.pyplot as plt

# Define the differential equation dy/dx = f(x, y)
# EDIT HERE: Replace the function below with your own ODE
# Example: For dy/dx = -2x*y, keep as is; otherwise, modify the return statement
def f(x, y):
    """
    The function defining the ODE dy/dx = f(x, y).
    Parameters:
        x (float): Independent variable (e.g., time or position)
        y (float): Dependent variable (solution)
    Returns:
        float: Value of dy/dx at (x, y)
    """
    return -2 * x * y  # Example ODE: dy/dx = -2xy

# EDIT HERE: Set the initial conditions and parameters
x0 = 0.0      # Initial value of x
y0 = 1.0      # Initial value of y at x0
h = 0.1       # Step size for Predictor-Corrector method
x_end = 2.0   # End value of x for the simulation

# Predictor-Corrector method implementation
def predictor_corrector(f, x0, y0, h, x_end):
    """
    Implements the Predictor-Corrector method (Euler predictor, trapezoidal corrector).
    Parameters:
        f (function): The ODE function dy/dx = f(x, y)
        x0 (float): Initial x value
        y0 (float): Initial y value
        h (float): Step size
        x_end (float): End value of x
    Returns:
        x_values (array): Array of x values
        y_values (array): Array of corresponding y values
    """
    # Initialize arrays to store x and y values
    x_values = np.arange(x0, x_end + h, h)
    y_values = np.zeros(len(x_values))
    y_values[0] = y0  # Set initial condition

    # Predictor-Corrector iteration
    for i in range(1, len(x_values)):
        x = x_values[i-1]
        y = y_values[i-1]
        # Predictor step (Euler method): y_p = y_n + h * f(x_n, y_n)
        y_pred = y + h * f(x, y)
        # Corrector step (Trapezoidal rule): y_n+1 = y_n + (h/2) * [f(x_n, y_n) + f(x_n+1, y_p)]
        x_next = x_values[i]
        y_values[i] = y + (h / 2) * (f(x, y) + f(x_next, y_pred))

    return x_values, y_values

# Run the Predictor-Corrector method
x_vals, y_vals = predictor_corrector(f, x0, y0, h, x_end)

# Print the results to the screen
# EDIT HERE: Adjust the print format if desired (e.g., change decimal places)
print("Predictor-Corrector Method Results:")
print("x\t\t y")
print("-" * 30)
for x, y in zip(x_vals, y_vals):
    print(f"{x:.2f}\t\t {y:.6f}")

# Plot the results
# EDIT HERE: Customize plot labels and title if desired
plt.figure(figsize=(8, 6))
plt.plot(x_vals, y_vals, 'b-', label='Predictor-Corrector Solution')
plt.title('Solution of ODE using Predictor-Corrector Method')
plt.xlabel('x')
plt.ylabel('y')
plt.grid(True)
plt.legend()
plt.savefig('predictor_corrector_solution.png')  # Save the plot
# EDIT HERE: Uncomment the line below if you want to display the plot interactively
# plt.show()