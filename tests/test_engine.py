import numpy as np
import pytest
from src.saddles_plotter.engine import generate_saddle_data, create_saddle_plot

def test_generate_saddle_data():
    a, b = 1.0, 2.0
    X, Y, Z = generate_saddle_data(a, b)
    
    assert X.shape == (100, 100)
    assert Y.shape == (100, 100)
    assert Z.shape == (100, 100)
    
    # Check first element: X= -5, Y=-5 -> z = 1*(-5)^2 - 2*(-5)^2 = 25 - 50 = -25
    assert np.isclose(Z[0, 0], a * (-5)**2 - b * (-5)**2)

def test_create_saddle_plot():
    a, b = 1.0, 1.0
    fig = create_saddle_plot(a, b)
    assert fig is not None
    fig.clf() # Fixed from cla()
