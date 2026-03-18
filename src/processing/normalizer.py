import re

UNICODE_ESCAPE_PATTERN = r"\\u[0-9a-fA-F]{4}"


def _decode_unicode_escapes(s: str) -> str:
    try:
        return s.encode("utf-8").decode("unicode_escape")
    except Exception:
        return s


def _fix_mojibake(s: str) -> str:
    """
    Fix trường hợp UTF-8 bị decode sai thành latin1
    ví dụ: â¢ → •
    """
    try:
        return s.encode("latin1").decode("utf-8")
    except Exception:
        return s


def _normalize_whitespace(s: str) -> str:
    # collapse whitespace
    s = re.sub(r"\s+", " ", s)
    return s.strip()


def _normalize_ligatures(s: str) -> str:
    """
    fix các ký tự hay gặp trong PDF:
    ﬁ → fi, ﬀ → ff
    """
    ligatures = {
        "ﬁ": "fi",
        "ﬀ": "ff",
        "ﬂ": "fl",
        "ﬃ": "ffi",
        "ﬄ": "ffl"
    }
    for k, v in ligatures.items():
        s = s.replace(k, v)
    return s


def clean_text(s: str) -> str:
    if not s:
        return ""
    if re.search(UNICODE_ESCAPE_PATTERN, s):
        s = _decode_unicode_escapes(s)

    s = _fix_mojibake(s)

    s = _normalize_ligatures(s)

    s = _normalize_whitespace(s)

    return s


def normalize_text(text: str) -> str:
    return clean_text(text)


def normalize_documents(docs):

    normalized_docs = []

    for doc in docs:

        raw_text = doc.get("raw_content", "")

        clean = normalize_text(raw_text)

        new_doc = {
            **doc,
            "content": clean  
        }

        if "raw_content" in new_doc:
            del new_doc["raw_content"]

        normalized_docs.append(new_doc)

    return normalized_docs