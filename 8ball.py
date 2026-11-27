import random
import time
import os
import sys
import subprocess

def main():
    if os.name != "nt":
        raise OSError("Windows is required.")

    subprocess.Popen(
        [
            sys.executable,
            "-u",
            "-m",
            "src.main"
        ],
        creationflags=subprocess.CREATE_NEW_CONSOLE
    )

if __name__ == "__main__":
    main()