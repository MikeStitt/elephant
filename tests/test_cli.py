import pytest
from pathlib import Path
from src.saddles_plotter.cli import parse_args, run_cli

def test_parse_args():
    args = parse_args(["--a", "1.5", "--b", "-2.0", "--output", "test_plot.png"])
    assert args.a == 1.5
    assert args.b == -2.0
    assert args.output == "test_plot.png"

def test_run_cli(tmp_path):
    # tmp_path is a pytest fixture that provides a temporary directory
    output_file = tmp_path / "subdir" / "out.png"
    args = parse_args(["--a", "1.0", "--b", "2.0", "--output", str(output_file)])
    
    run_cli(args)
    
    assert output_file.exists()
    assert output_file.suffix == ".png"

def test_run_cli_creates_dirs(tmp_path):
    # Test if it creates directories automatically as per implementation
    output_file = tmp_path / "new_dir" / "test.png"
    args = parse_args(["--a", "1.0", "--b", "2.0", "--output", str(output_file)])
    
    run_cli(args)
    assert output_file.exists()
