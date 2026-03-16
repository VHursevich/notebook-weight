import argparse, json


def sizes(book):
    if (
        not isinstance(book, dict)
        or book.get("nbformat") != 4
        or not isinstance(book.get("cells"), list)
    ):
        raise ValueError("expected nbformat 4")
    results = []
    for index, cell in enumerate(book["cells"], 1):
        if not isinstance(cell, dict):
            raise ValueError(f"invalid cell {index}")
        outputs = cell.get("outputs", [])
        if not isinstance(outputs, list):
            raise ValueError("invalid output list")
        if outputs:
            n = len(
                json.dumps(outputs, separators=(",", ":"), ensure_ascii=False).encode()
            )
            results.append((n, index, len(outputs)))
    return sorted(results, key=lambda row: -row[0])


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("file")
    p.add_argument("--top", type=int, default=10)
    a = p.parse_args()
    if a.top <= 0:
        p.error("top must be positive")
    try:
        with open(a.file, encoding="utf-8") as f:
            rows = sizes(json.load(f))
    except (OSError, ValueError) as e:
        p.error(str(e))
    print("bytes\tcell\toutputs")
    for row in rows[: a.top]:
        print(*row, sep="\t")
