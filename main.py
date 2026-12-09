from pathlib import Path

STORY = "For a year Eli kept the porch light burning for his runaway daughter, and tonight he turned it off, because she had come home and switched it on herself."

TARGET = Path("/output") / "entry.txt"


def ready_folder(folder):
    folder.mkdir(parents=True, exist_ok=True)
    folder.chmod(0o755)


def store_sentence(path, sentence):
    path.write_bytes(sentence.encode("utf-8"))
    path.chmod(0o644)


def run():
    ready_folder(TARGET.parent)
    store_sentence(TARGET, STORY)


if __name__ == "__main__":
    run()
