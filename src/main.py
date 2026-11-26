import sys, argparse
from translator import toAssembler

def compile(filename: str, output_file: str):
    try:
        leng = len(filename.split("."))
        if filename.split(".")[leng - 1]:
            print("Not a DrugLess file. Compiling anyway.")
    except Exception as e:
        print("Not a DrugLess file. Compiling anyway.")
    toAssembler(filename)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        prog="DrugLess language compiler",
        description="Compile program writen in DrugLess programming language",
        epilog=" #dont_do_drugs"
    )
    parser.add_argument("filename")
    parser.add_argument("-o", "--output", required=True)
    args = parser.parse_args()
    compile(args.filename, args.output)