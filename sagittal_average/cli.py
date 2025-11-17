from argparse import ArgumentParser, ArgumentDefaultsHelpFormatter
from .averages import run_averages

def main():
    parser = ArgumentParser(description="Calculates the sagittal average")
    parser.add_argument("file_input", nargs="?", default="brain_sample.csv")
    parser.add_argument("--file_output", "-o", default="brain_average.csv")
    args = parser.parse_args()
    run_averages(args.file_input, args.file_output)
