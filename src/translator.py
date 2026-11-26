from spliter import splitInstructions
from processor import process

def toAssembler(filename: str):
    inst = splitInstructions(filename)
    for everyInstruction in inst:
        process(everyInstruction)