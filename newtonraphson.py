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

# Define the derivative f'(x)
# EDIT HERE: Replace the derivative below with the derivative of your f(x)
# Example: For f(x) = x^2 - 4, f'(x) = 2x, keep as is; otherwise, modify the return statement
def f_prime(x):
    """
    The derivative of f(x).
    Parameters:
        x (float): Independent variable
    Returns:
        float: Value of f'(x)
    """
    return 2 * x  # Example: f'(x) = 2x

# EDIT HERE: Set the initial conditions and parameters
x0 = 1.0          # Initial guess for the root
tolerance = 1e-6  # Tolerance for convergence (stop when |f(x)| < tolerance)
max_iterations = 100  # Maximum number of iterations to prevent infinite loops

# Newton-Raphson method implementation
def newton_raphson(f, f_prime, x0, tolerance, max_iterations):
    """
    Implements the Newton-Raphson method to find a root of f(x) = 0.
    Parameters:
        f (function): The function f(x) whose root is sought
        f_prime (function): The derivative of f(x)
        x0 (float): Initial guess for the root
        tolerance (float): Convergence criterion (|f(x)| < tolerance)
        max_iterations (int): Maximum number of iterations
    Returns:
        float: Approximate root of the equation
        list: List of iteration details [x_n, f(x_n), f'(x_n)] for printing
    """
    x_n = x0
    iterations = [[x_n, f(x_n), f_prime(x_n)]]  # Store [x_n, f(x_n), f'(x_n)] for each step

    for i in range(max_iterations):
        fx = f(x_n)
        fpx = f_prime(x_n)
        
        # Check for division by zero
        if abs(fpx) < 1e-10:
            print("Error: Derivative is too small, method may fail.")
            break
        
        # Newton-Raphson update: x_n+1 = x_n - f(x_n) / f'(x_n)
        x_next = x_n - fx / fpx
        
        # Store iteration details
        iterations.append([x_next, f(x_next), f_prime(x_next)])
        
        # Check for convergence
        if abs(f(x_next)) < tolerance:
            break
            
        x_n = x_next
    
    return x_next, iterations

# Run the Newton-Raphson method
root, iterations = newton_raphson(f, f_prime, x0, tolerance, max_iterations)

# Print the results to the screen
# EDIT HERE: Adjust the print format if desired (e.g., change decimal places)
print("Newton-Raphson Method Results:")
print("Iteration\t x_n\t\t f(x_n)\t\t f'(x_n)")
print("-" * 60)
for i, (x, fx, fpx) in enumerate(iterations):
    print(f"{i}\t\t {x:.6f}\t\t {fx:.6f}\t\t {fpx:.6f}")

# Print the final root
# EDIT HERE: Adjust the print format for the final root if desired
print("\nFinal Root Approximation:")
print(f"x = {root:.6f}, f(x) = {f(root):.6f}")