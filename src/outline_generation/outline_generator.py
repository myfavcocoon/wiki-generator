from llm.llm_client import generate
from outline_generation.outline_prompt import build_outline_prompt
from config import OUTLINE_MODEL


def generate_outline(concept, docs):

    docs = docs[:5]
    context_parts = []

    for i, doc in enumerate(docs, 1):

        text = doc.get("content", "")

        if not text:
            continue

        context_parts.append(
            f"Document {i}:\n{text}"
        )

    context = "\n\n".join(context_parts)

    prompt = build_outline_prompt(
        concept=concept,
        context=context
    )

    outline = generate(
        model=OUTLINE_MODEL,
        prompt=prompt
    )

    return outline