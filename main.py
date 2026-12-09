from pathlib import Path

STORY = "For a year Eli kept the porch light burning for his runaway daughter, and tonight he turned it off, because she had come home and switched it on herself."

TARGET = Path("/output") / "entry.txt"


def ensure_parent(path):
    path.parent.mkdir(parents=True, exist_ok=True)


def save_entry(path, sentence):
    path.write_bytes(sentence.encode("utf-8"))
    path.chmod(0o644)


def run():
    ensure_parent(TARGET)
    save_entry(TARGET, STORY)


if __name__ == "__main__":
    run()
