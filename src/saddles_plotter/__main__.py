from .cli import parse_args, run_cli

def main():
    args = parse_args()
    run_cli(args)

if __name__ == "__main__":
    main()
