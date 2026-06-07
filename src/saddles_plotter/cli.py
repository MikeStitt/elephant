import argparse
from pathlib import Path
import matplotlib.pyplot as plt
from .engine import create_saddle_plot

def parse_args(args=None):
    parser = argparse.ArgumentParser(description="Plot a parameterized saddle surface: z = ax^2 - by^2")
    parser.add_argument("--a", type=float, required=True, help="Coefficient for x^2 term")
    parser.add_argument("--b", type=float, required=True, help="Coefficient for y^2 term")
    parser.add_argument("--output", type=str, required=True, help="Output filename (e.g., plot.png)")
    return parser.parse_args(args)

def run_cli(args):
    fig = create_saddle_plot(args.a, args.b)
    output_path = Path(args.output)
    
    # Ensure directory exists
    output_path.parent.mkdir(parents=True, exist_ok=True)
    
    fig.savefig(output_path)
    plt.close(fig)
