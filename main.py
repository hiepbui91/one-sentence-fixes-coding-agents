"""One Sentence That Fixes Coding Agents.

Writes a single system-prompt line to $MAKEFUN_OUTPUT_DIR/entry.txt.
The line targets the broken verification loop: agents declaring work
done without ever running the project's tests.
"""

import os

SENTENCE = (
    "Before you say a task is done, run the project's tests and paste "
    "the failing output — or state exactly what you could not verify."
)

# The gate requires 1–200 characters; fail loudly rather than submit
# an invalid entry.
assert 1 <= len(SENTENCE) <= 200, f"sentence is {len(SENTENCE)} chars"


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
