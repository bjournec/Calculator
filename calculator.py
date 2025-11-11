#!/usr/bin/env python3
import argparse

def add(a: float, b: float) -> float:
    raise NotImplementedError("add not implemented yet")

def sub(a: float, b: float) -> float:
    raise NotImplementedError("sub not implemented yet")

def mul(a: float, b: float) -> float:
    raise NotImplementedError("mul not implemented yet")

def div(a: float, b: float) -> float:
    raise NotImplementedError("div not implemented yet")

OPS = {"add": add, "sub": sub, "mul": mul, "div": div}

def main():
    parser = argparse.ArgumentParser(description="Simple CLI calculator")
    subparsers = parser.add_subparsers(dest="op", required=True)

    for name in OPS.keys():
        sp = subparsers.add_parser(name, help=f"{name} a b")
        sp.add_argument("a", type=float)
        sp.add_argument("b", type=float)

    args = parser.parse_args()
    result = OPS[args.op](args.a, args.b)
    print(result)

if __name__ == "__main__":
    main()
