from outline_generation.outline_parser import extract_subsections
from retrieval.retriever import retrieve_context
from article_generation.article_prompt import build_section_prompt
from llm.llm_client import generate
from utils.citation_manager import CitationManager
from config import ARTICLE_MODEL


def generate_article(concept, outline_text):
    subsections = extract_subsections(outline_text)
    citation_manager = CitationManager()
    article_sections = []

    for sub in subsections:
        title = sub["title"]
        query = f"{concept} {title}"
        contexts, doc_ids = retrieve_context(query)
        prompt = build_section_prompt(title, contexts)
        raw_section = generate(model=ARTICLE_MODEL, prompt=prompt)

        mapped_section = citation_manager.map_local_to_global(
            raw_section,
            doc_ids,
            contexts
        )
        article_sections.append(f"## {title}\n\n{mapped_section}")

    article = "\n\n".join(article_sections)

    references = citation_manager.export_references()
    article += "\n\n## References\n\n" + references

    return {
        "article": article,
        "snippets": citation_manager.get_snippet_dict()
    }