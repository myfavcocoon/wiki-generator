import asyncio

from outline_generation.outline_parser import extract_subsections
from retrieval.retriever import retrieve_context
from article_generation.article_prompt import build_section_prompt
from llm.llm_client import generate_async
from utils.citation_manager import CitationManager
from config import ARTICLE_MODEL


async def _generate_subsection(concept, sub):
    title = sub["title"]
    query = f"{concept} {title}"

    contexts, doc_ids = await asyncio.to_thread(retrieve_context, query)
    prompt = build_section_prompt(title, contexts)
    raw_section = await generate_async(model=ARTICLE_MODEL, prompt=prompt)

    return {
        "title": title,
        "contexts": contexts,
        "doc_ids": doc_ids,
        "raw_section": raw_section,
    }


async def generate_article_async(concept, outline_text):
    subsections = extract_subsections(outline_text)
    citation_manager = CitationManager()
    article_sections = []

    tasks = [_generate_subsection(concept, sub) for sub in subsections]
    results = await asyncio.gather(*tasks)

    # Keep citation numbering deterministic by mapping in subsection order.
    for result in results:
        mapped_section = citation_manager.map_local_to_global(
            result["raw_section"],
            result["doc_ids"],
            result["contexts"]
        )
        article_sections.append(f"## {result['title']}\n\n{mapped_section}")

    article = "\n\n".join(article_sections)

    references = citation_manager.export_references()
    article += "\n\n## References\n\n" + references

    return {
        "article": article,
        "snippets": citation_manager.get_snippet_dict()
    }


def generate_article(concept, outline_text):
    return asyncio.run(generate_article_async(concept, outline_text))