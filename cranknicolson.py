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

# Define the partial derivative df/dy for Newton-Raphson
# EDIT HERE: Replace the function below with the derivative of f with respect to y
# Example: For f(x, y) = -2x*y, df/dy = -2x, keep as is; otherwise, modify the return statement
def df_dy(x, y):
    """
    The partial derivative of f(x, y) with respect to y.
    Parameters:
        x (float): Independent variable
        y (float): Dependent variable
    Returns:
        float: Value of df/dy at (x, y)
    """
    return -2 * x  # Example: df/dy = -2x

# EDIT HERE: Set the initial conditions and parameters
x0 = 0.0          # Initial value of x
y0 = 1.0          # Initial value of y at x0
h = 0.1           # Step size for Crank-Nicolson method
x_end = 2.0       # End value of x for the simulation
tolerance = 1e-6  # Tolerance for Newton-Raphson convergence at each step
max_iterations = 10  # Maximum Newton-Raphson iterations per step

# Crank-Nicolson method implementation
def crank_nicolson(f, df_dy, x0, y0, h, x_end, tolerance, max_iterations):
    """
    Implements the Crank-Nicolson method to solve an ODE.
    Uses Newton-Raphson to solve the implicit equation at each step.
    Parameters:
        f (function): The ODE function dy/dx = f(x, y)
        df_dy (function): Partial derivative of f with respect to y
        x0 (float): Initial x value
        y0 (float): Initial y value
        h (float): Step size
        x_end (float): End value of x
        tolerance (float): Convergence criterion for Newton-Raphson
        max_iterations (int): Maximum Newton-Raphson iterations per step
    Returns:
        x_values (array): Array of x values
        y_values (array): Array of corresponding y values
    """
    # Initialize arrays to store x and y values
    x_values = np.arange(x0, x_end + h, h)
    y_values = np.zeros(len(x_values))
    y_values[0] = y0  # Set initial condition

    # Crank-Nicolson iteration
    for i in range(1, len(x_values)):
        x_n = x_values[i-1]
        y_n = y_values[i-1]
        x_n1 = x_values[i]

        # Initial guess for y_{n+1} (using Euler method for simplicity)
        y_guess = y_n + h * f(x_n, y_n)

        # Newton-Raphson to solve implicit equation: g(y) = y - y_n - (h/2) * [f(x_n, y_n) + f(x_n+1, y)] = 0
        for _ in range(max_iterations):
            g = y_guess - y_n - (h / 2) * (f(x_n, y_n) + f(x_n1, y_guess))
            g_prime = 1 - (h / 2) * df_dy(x_n1, y_guess)
            
            # Check for division by zero
            if abs(g_prime) < 1e-10:
                print(f"Warning: Derivative too small at x = {x_n1:.2f}, using last guess.")
                break
                
            # Newton-Raphson update
            y_next = y_guess - g / g_prime
            
            # Check for convergence
            if abs(y_next - y_guess) < tolerance:
                y_guess = y_next
                break
                
            y_guess = y_next
        
        y_values[i] = y_guess

    return x_values, y_values

# Run the Crank-Nicolson method
x_vals, y_vals = crank_nicolson(f, df_dy, x0, y0, h, x_end, tolerance, max_iterations)

# Print the results to the screen
# EDIT HERE: Adjust the print format if desired (e.g., change decimal places)
print("Crank-Nicolson Method Results:")
print("x\t\t y")
print("-" * 30)
for x, y in zip(x_vals, y_vals):
    print(f"{x:.2f}\t\t {y:.6f}")

# Plot the results
# EDIT HERE: Customize plot labels and title if desired
plt.figure(figsize=(8, 6))
plt.plot(x_vals, y_vals, 'b-', label='Crank-Nicolson Solution')
plt.title('Solution of ODE using Crank-Nicolson Method')
plt.xlabel('x')
plt.ylabel('y')
plt.grid(True)
plt.legend()
plt.savefig('crank_nicolson_solution.png')  # Save the plot
# EDIT HERE: Uncomment the line below if you want to display the plot interactively
# plt.show()