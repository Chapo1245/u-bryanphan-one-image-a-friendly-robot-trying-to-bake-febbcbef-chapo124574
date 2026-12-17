"""Entry: a tiny flour-dusted robot proudly holding a lopsided sourdough loaf.

The artwork ships as image.png beside this file; running the program
copies it to /output/entry.png for the judge.
"""

import os
import shutil


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "image.png")
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(source, "/output/entry.png")
    print("wrote /output/entry.png (%d bytes)" % os.path.getsize(source))


if __name__ == "__main__":
    main()
