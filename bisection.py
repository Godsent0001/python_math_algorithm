import numpy as np

# Define the function f(x) whose root we want to find
# EDIT HERE: Replace the function below with your own f(x)
# Example: For f(x) = x^2 - 4, keep as is; otherwise, modify the return statement
def f(x):
    """
    The function f(x) for which we seek a root (i.e., f(x) = 0).
    Parameters:
        x (float): Independent variable
    Returns:
        float: Value of f(x)
    """
    return x**2 - 4  # Example: f(x) = x^2 - 4

# EDIT HERE: Set the initial interval and parameters
a = 1.0           # Left endpoint of the initial interval
b = 3.0           # Right endpoint of the initial interval
tolerance = 1e-6  # Tolerance for convergence (stop when |b - a| < tolerance or |f(c)| < tolerance)
max_iterations = 100  # Maximum number of iterations to prevent infinite loops

# Bisection method implementation
def bisection(f, a, b, tolerance, max_iterations):
    """
    Implements the Bisection method to find a root of f(x) = 0.
    Parameters:
        f (function): The function f(x) whose root is sought
        a (float): Left endpoint of the initial interval
        b (float): Right endpoint of the initial interval
        tolerance (float): Convergence criterion (|b - a| < tolerance or |f(c)| < tolerance)
        max_iterations (int): Maximum number of iterations
    Returns:
        float: Approximate root of the equation
        list: List of iteration details [a_n, b_n, c_n, f(c_n)] for printing
    """
    # Check if the interval is valid (f(a) * f(b) < 0)
    if f(a) * f(b) >= 0:
        print("Error: f(a) and f(b) must have opposite signs for the Bisection method.")
        return None, []

    iterations = []  # Store [a_n, b_n, c_n, f(c_n)] for each step
    for i in range(max_iterations):
        # Compute midpoint
        c = (a + b) / 2
        fc = f(c)
        # Store iteration details
        iterations.append([a, b, c, fc])
        
        # Check for convergence
        if abs(fc) < tolerance or (b - a) / 2 < tolerance:
            break
            
        # Update interval based on the sign of f(c)
        if f(a) * fc < 0:
            b = c
        else:
            a = c
    
    # Return the final midpoint as the root
    return c, iterations

# Run the Bisection method
root, iterations = bisection(f, a, b, tolerance, max_iterations)

# Print the results to the screen
# EDIT HERE: Adjust the print format if desired (e.g., change decimal places)
if root is not None:
    print("Bisection Method Results:")
    print("Iteration\t a_n\t\t b_n\t\t c_n\t\t f(c_n)")
    print("-" * 60)
    for i, (a_n, b_n, c_n, fc_n) in enumerate(iterations):
        print(f"{i}\t\t {a_n:.6f}\t\t {b_n:.6f}\t\t {c_n:.6f}\t\t {fc_n:.6f}")

    # Print the final root
    # EDIT HERE: Adjust the print format for the final root if desired
    print("\nFinal Root Approximation:")
    print(f"x = {root:.6f}, f(x) = {f(root):.6f}")