def build_section_prompt(title, contexts):

    context_block = ""

    for i, c in enumerate(contexts):
        context_block += f"[{i+1}] {c}\n\n"

    prompt = f"""
Write a clean, concise encyclopedia-style section.

Section title:
{title}

Sources:
{context_block}

Citation format:

- Use numeric citations in square brackets: [1], [2], [3]
- Citations appear at the end of sentences
- Multiple citations can be combined: [1][2]
- Citation numbers must match the provided sources exactly

Math formatting:

- Use LaTeX for mathematical expressions
- Inline math MUST use single dollar delimiters: $...$
- Display equations MUST use double dollar delimiters: $$...$$
- Ensure all math expressions are properly closed and valid LaTeX

Formatting:

- Output plain text
- Do not include any headings in the returned text
- Use standard sentences and paragraphs
- Avoid alternative citation systems (e.g., XML/HTML-style references or named references)
- Avoid wiki-specific markup such as bracketed links

Return only the section text.
"""

    return prompt