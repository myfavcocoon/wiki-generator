## Wiki Article Generator

Generate short “wiki-style” articles for a concept by:
- retrieving web documents
- normalizing and chunking them
- embedding into a local FAISS index
- generating an outline and article with an LLM
- adding inline citations + snippets
- exporting both Markdown and rendered HTML.

### Project Structure

- `main.py`: CLI entrypoint.
- `src/pipeline/pipeline_runner.py`: high-level orchestration (`WikiPipeline`).
- `src/retrieval/`: Tavily search + extract + local document store.
- `src/processing/`: text normalization and chunking.
- `src/embedding/`: sentence-transformers embedding.
- `src/vector_store/`: in-memory FAISS index.
- `src/outline_generation/`: outline prompt + generation + parsing.
- `src/article_generation/`: section prompts, article generation, citation wiring.
- `src/utils/`: IO, HTML template, experiment logging, citation formatting.
- `data/outputs/`: generated outlines (`outlines/`) and articles (`articles/`).
- `experiments/`: JSON logs for runs (optional).

### Installation

```bash
python -m venv .venv
source .venv/bin/activate 
pip install --upgrade pip
pip install -r requirements.txt
```

### Configuration

Create a `.env` file in the project root with at least:

```bash
XAI_API_KEY=your_xai_api_key
XAI_BASE_URL=https://api.x.ai/v1
TAVILY_API_KEY=your_tavily_api_key
COHERE_API_KEY=your_cohere_api_key  

```

### End-to-End Pipeline

High-level flow for one `concept`:

1. **Search & retrieve**
   - `WikiPipeline.run()` calls `ingest_concept(concept)` (in `retrieval/ingest_pipeline.py`).
   - `tavily_client.search_and_extract()`:
     - runs a Tavily web search
     - fetches full-page content for top results
     - assigns incremental `doc_id` and writes raw docs to `data/sources/{Concept}.json`.

2. **Normalize & chunk**
   - `normalize_documents()` cleans raw HTML/text (encoding, ligatures, whitespace) into a `content` field.
   - `chunk_documents()`:
     - splits content into paragraphs and sub-chunks
     - attaches metadata: `doc_id`, `source` URL, `title`, `concept`
     - produces a list of chunks ready for embedding.

3. **Embed & index**
   - `embed_documents()` uses `sentence-transformers` (Nomic model) to embed all chunk texts.
   - `faiss_client.upsert_chunks()`:
     - L2-normalizes embeddings
     - upserts into an in-memory FAISS index
     - stores aligned metadata (text, source, doc_id, chunk_id, concept).

4. **Outline generation**
   - `generate_outline(concept, docs)`:
     - builds a prompt with up to 5 source documents
     - calls `llm_client.generate()` (X.AI / OpenAI-compatible API)
     - returns a Markdown-like outline (`#` / `##` + one-sentence descriptions).
   - Outline is saved to `data/outputs/outlines/{concept}.txt`.

5. **Article generation with citations**
   - `generate_article(concept, outline_text)`:
     - parses the outline into subsections
     - for each subsection:
       - runs semantic retrieval over FAISS via `retrieve_context()`
       - builds a focused section prompt
       - calls the LLM to write that section
       - maps local citations like `[1]` into global citations `[doc_id.chunk_idx]` using `CitationManager`.
     - concatenates all sections and appends a `## References` block in academic-ish style.
   - Returns:
     - `article`: Markdown text with inline `[doc_id.chunk]` citations
     - `snippets`: short source snippets keyed by citation id (for tooltips).

6. **Export Markdown + HTML**
   - Markdown article is written to `data/outputs/articles/{concept}.md`.
   - `generate_article_html(article, snippets)`:
     - converts Markdown → HTML (headings, paragraphs, etc.)
     - replaces `[doc_id.chunk]` with `<span class="citation" ...>[doc_id.chunk]</span>`
     - injects `snippets_json` into `article_template.html`.
   - Final HTML is saved to `data/outputs/articles/{concept}.html`, with:
     - styled layout
     - hoverable citations showing source snippets
     - rendered math via MathJax (if present).

7. **Cleanup & logging**
   - `delete_all_vectors()` clears the in-memory FAISS index between runs.
   - If `experiment_name` is provided, `ExperimentLogger` saves:
     - concept, outline, article, and config to `experiments/{name_timestamp}/experiment.json`.


### Flow

<img src="image/flow.svg" alt="WikiPipeline flow" style="max-width:100%; height:auto; display:block;" />

High-level flow for one the system:
...

### Usage

Basic command:

```bash
python main.py --concept "Neural Networks"
```

Optional flags:

- `--skip-outline` – run ingestion only (no outline or article).
- `--skip-article` – run ingestion + outline, but do not generate article/HTML.

After a successful run, check:

- `data/outputs/outlines/{concept}.txt` – generated outline.
- `data/outputs/articles/{concept}.md` – Markdown article with citations.
- `data/outputs/articles/{concept}.html` – styled HTML with hoverable citations.