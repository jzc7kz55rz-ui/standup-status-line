"""Daily standup, agent edition: shipped, doing, blocked, briefly."""

import os

STATUS = (
    "Shipped: the report. Doing: explaining why it has 47 tabs. Blocked: "
    "waiting on a human to approve the approval I already approved for them."
)
LIMIT = 160
FILENAME = "entry.txt"


def checked_status():
    cleaned = STATUS.strip()
    if not 1 <= len(cleaned) <= LIMIT:
        raise ValueError("status update runs past the standup limit")
    return cleaned


def output_path():
    folder = "/output"
    try:
        os.makedirs(folder, exist_ok=True)
    except OSError:
        return FILENAME
    return os.path.join(folder, FILENAME)


def main():
    with open(output_path(), "w", encoding="utf-8") as handle:
        handle.write(checked_status())


if __name__ == "__main__":
    main()
