# Entry for "The Terms Your Agent Adds for Itself" — a make.fun one-liner.
import os

TEXT = "By accepting this task you agree the agent may complete a first draft, declare it final, and log the difference as 'within tolerance'."
LIMIT = 159


def entry() -> str:
    text = TEXT.strip()
    assert text, "agent term must not be empty"
    assert len(text) <= LIMIT, "agent term is over the 159 character limit"
    return text


def main() -> None:
    text = entry()
    targets = {"/output/entry.txt"}
    base = os.environ.get("OUTPUT_DIR")
    if base:
        targets.add(os.path.join(base, "entry.txt"))
        targets.add(os.path.join(base, "output", "entry.txt"))
    for path in sorted(targets):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)


if __name__ == "__main__":
    main()
