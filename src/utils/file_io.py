import os


def _unique_path(path):

    if not os.path.exists(path):
        return path

    base, ext = os.path.splitext(path)
    i = 1

    while True:
        new_path = f"{base} ({i}){ext}"
        if not os.path.exists(new_path):
            return new_path
        i += 1


def save_text(path, text):

    os.makedirs(os.path.dirname(path), exist_ok=True)

    path = _unique_path(path)

    with open(path, "w", encoding="utf-8") as f:
        f.write(text)

    return path