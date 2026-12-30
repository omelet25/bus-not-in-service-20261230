"""Write the bus's one-sentence excuse to /output/entry.txt."""

import os

SENTENCE = (
    'I rolled past your stop because, in my heart, my sign said '
    '"Not in Service," whatever my forehead claimed.'
)
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    data = (SENTENCE + "\n").encode("utf-8")
    fd = os.open(OUTPUT_PATH, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.fchmod(fd, 0o644)
        view = memoryview(data)
        while view:
            written = os.write(fd, view)
            view = view[written:]
    finally:
        os.close(fd)


if __name__ == "__main__":
    main()
