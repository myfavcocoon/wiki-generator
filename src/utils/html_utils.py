import re
import json
from pathlib import Path

import markdown 


def generate_article_html(article, snippets):
    """
    - Nhận vào article dạng Markdown (có ## heading, xuống dòng, ...).
    - Convert Markdown -> HTML đầy đủ.
    - Sau đó thay các citation [1], [1.2] bằng <span class="citation" ...>[1.2]</span>.
    - Gắn vào article_template.html cùng với snippets_json cho tooltip JS.
    """

    template_path = Path(__file__).parent / "article_template.html"

    if not template_path.exists():
        return f"Error: Template not found at {template_path}"

    with open(template_path, "r", encoding="utf-8") as f:
        template = f.read()

    html_body = markdown.markdown(
        article,
        extensions=["extra", "sane_lists"]
    )

    def escape_html(s: str) -> str:
        return (
            s.replace("&", "&amp;")
             .replace("<", "&lt;")
             .replace(">", "&gt;")
             .replace('"', "&quot;")
        )
    def replace_citation(match):
        cit_id = match.group(1)

        raw_snippet = snippets.get(cit_id, "Snippet not found")
        tooltip = escape_html(raw_snippet)

        return f'<span class="citation" data-tooltip="{tooltip}">[{cit_id}]</span>'

    article_html = re.sub(
        r'\[(\d+(?:\.\d+)?)\]',
        replace_citation,
        html_body
    )

    snippets_json = json.dumps(snippets, ensure_ascii=False)

    html = template.replace("{{article_html}}", article_html)
    html = html.replace("{{snippets_json}}", snippets_json)

    return html