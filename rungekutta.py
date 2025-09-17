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
h = 0.1       # Step size for Runge-Kutta method
x_end = 2.0   # End value of x for the simulation

# Runge-Kutta (RK4) method implementation
def runge_kutta(f, x0, y0, h, x_end):
    """
    Implements the fourth-order Runge-Kutta (RK4) method to solve an ODE.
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

    # Runge-Kutta (RK4) iteration
    for i in range(1, len(x_values)):
        x = x_values[i-1]
        y = y_values[i-1]
        # Compute the four RK4 coefficients
        k1 = f(x, y)
        k2 = f(x + h/2, y + (h/2) * k1)
        k3 = f(x + h/2, y + (h/2) * k2)
        k4 = f(x + h, y + h * k3)
        # Update y using weighted average: y_n+1 = y_n + (h/6) * (k1 + 2*k2 + 2*k3 + k4)
        y_values[i] = y + (h/6) * (k1 + 2*k2 + 2*k3 + k4)

    return x_values, y_values

# Run the Runge-Kutta method
x_vals, y_vals = runge_kutta(f, x0, y0, h, x_end)

# Print the results to the screen
# EDIT HERE: Adjust the print format if desired (e.g., change decimal places)
print("Runge-Kutta (RK4) Method Results:")
print("x\t\t y")
print("-" * 30)
for x, y in zip(x_vals, y_vals):
    print(f"{x:.2f}\t\t {y:.6f}")

# Plot the results
# EDIT HERE: Customize plot labels and title if desired
plt.figure(figsize=(8, 6))
plt.plot(x_vals, y_vals, 'b-', label='Runge-Kutta (RK4) Solution')
plt.title('Solution of ODE using Runge-Kutta (RK4) Method')
plt.xlabel('x')
plt.ylabel('y')
plt.grid(True)
plt.legend()
plt.savefig('runge_kutta_solution.png')  # Save the plot
# EDIT HERE: Uncomment the line below if you want to display the plot interactively
# plt.show()