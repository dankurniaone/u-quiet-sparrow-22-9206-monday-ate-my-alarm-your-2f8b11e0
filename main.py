import os

LINE = (
    "Sorry, boss. My alarm woke Mrs Hart, who banged on the wall "
    "till I killed it. She knows where I live; you just know "
    "where I work."
)


def entry_paths():
    paths = ["/output/entry.txt", os.path.join("output", "entry.txt")]
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        paths.insert(0, os.path.join(output_dir, "entry.txt"))
    seen = []
    for path in paths:
        if path not in seen:
            seen.append(path)
    return seen


def write_entry():
    for path in entry_paths():
        try:
            os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(LINE + "\n")
        except OSError:
            continue


if __name__ == "__main__":
    write_entry()
