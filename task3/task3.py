from colorama import Fore, Style
from pathlib import Path
import os
import sys

LEVEL_OFFSET = 4
FILE_COLOR = Fore.YELLOW
DIR_COLOR = Fore.LIGHTBLUE_EX
ERROR_COLOR = Fore.RED

def process_dir(path, offset=0):
    parent_dir = os.getcwd()
    try:
        os.chdir(path)
    except Exception as e:
        print(ERROR_COLOR + f"Can't read dir {path}: {e}" + Style.RESET_ALL)
        os.chdir(parent_dir)
        return
    directory = Path('.')
    for entry in directory.iterdir():
        if entry.is_dir():
            print(DIR_COLOR + " "*offset + entry.name + "/" + Style.RESET_ALL)
            process_dir(entry, offset+LEVEL_OFFSET)
        else:
            print(FILE_COLOR + " "*offset + entry.name + Style.RESET_ALL)
    os.chdir(parent_dir)



def main():
    argv = sys.argv
    if len(sys.argv) < 2:
        print(f"Usage: {sys.argv[0]} <path>")
    else:
        path = Path(sys.argv[1])
        if path.exists():
            process_dir(path)
        else:
            print(f"Path {path} not found")



if __name__ == "__main__":
    main()
