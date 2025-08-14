import argparse
from src.fact_checker import check_fact

def run_cli():
    parser = argparse.ArgumentParser()
    parser.add_argument("--claim", type=str, default="The capital of France is Paris.")
    args = parser.parse_args()
    out = check_fact(args.claim)
    print("Initial:", out["initial"])
    print("Final:", out["final"])