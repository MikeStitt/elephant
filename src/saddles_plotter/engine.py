import numpy as np
import matplotlib.pyplot as plt

def generate_saddle_data(a: float, b: float, resolution: int = 100) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Generates X, Y grid and calculates Z values for a saddle surface z = ax^2 - by^2."""
    x = np.linspace(-5, 5, resolution)
    y = np.linspace(-5, 5, resolution)
    X, Y = np.meshgrid(x, y)
    Z = a * X**2 - b * Y**2
    return X, Y, Z

def create_saddle_plot(a: float, b: float) -> plt.Figure:
    """Creates a 3D surface plot for the saddle surface."""
    X, Y, Z = generate_saddle_data(a, b)
    fig = plt.figure()
    ax = fig.add_subplot(111, projection='3d')
    surf = ax.plot_surface(X, Y, Z, cmap='viridis')
    ax.set_xlabel('X')
    ax.set_ylabel('Y')
    ax.set_zlabel('Z')
    fig.colorbar(surf, shrink=0.5, aspect=5)
    return fig
