import numpy as np

def f(x, y):
    """
    The function defining the ODE dy/dx = f(x, y).
    Parameters:
        x (float): Independent variable (e.g., time or position)
        y (float): Dependent variable (solution)
    Returns:
        float: Value of dy/dx at (x, y)
    """
    return (1+2*x)/(y+x) # Example ODE: dy/dx = -2xy

# EDIT HERE: Set the initial conditions and parameters
x0 = 0.0      # Initial value of x
y0 = 8.0     # Initial value of y at x0
h = 0.8      # Step size for Euler method
x_end = 0.5  # End value of x for the simulation

# Euler method implementation
def euler_method(f, x0, y0, h, x_end):
    """
    Implements the Euler method to solve an ODE.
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

    # Euler method iteration
    for i in range(1, len(x_values)):
        x = x_values[i-1]
        y = y_values[i-1]
        y_values[i] = y + h * f(x, y)  # Euler step: y_n+1 = y_n + h * f(x_n, y_n)

    return x_values, y_values

# Run the Euler method
x_vals, y_vals = euler_method(f, x0, y0, h, x_end)

# Print the results to the screen
# EDIT HERE: Adjust the print format if desired (e.g., change decimal places)
print("Euler Method Results:")
print("x\t\t y")
print("-" * 30)
for x, y in zip(x_vals, y_vals):
    print(f"{x:.2f}\t\t {y:.6f}")

