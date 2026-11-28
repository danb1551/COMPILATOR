def splitInstructions(filename: str):
    with open(filename, "r") as f:
        code = f.read()
        print(split(code))
        return split(code)

def split(code: str) :
    return removeEmptyLines(removeComments([x.strip() for x in code.split("\n")]))

def removeEmptyLines(code: str):
    return [x for x in code if x == "" or x == " "]

def removeComments(code: list[str]):
    return [x for x in code if not x.startswith(";")]