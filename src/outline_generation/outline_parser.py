import re


def extract_subsections(outline_text):
    lines = outline_text.split("\n")

    subsections = []
    current = None

    for line in lines:

        if line.startswith("## "):
            current = {
                "title": line.replace("## ", "").strip(),
                "content": []
            }
            subsections.append(current)

        elif current:
            current["content"].append(line)

    return subsections