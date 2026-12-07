"""Copy the entry text to the grading output path (standard library only)."""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    os.makedirs("/output", exist_ok=True)
    shutil.copy(os.path.join(HERE, "entry.txt"), "/output/entry.txt")
    print("entry written to /output/entry.txt")


if __name__ == "__main__":
    main()
