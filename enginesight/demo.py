"""Run the enginesight demo and write results.json."""


def main():
    try:
        from model import run
    except ImportError:
        from .model import run
    run()


if __name__ == "__main__":
    main()
