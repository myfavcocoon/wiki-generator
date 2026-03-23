from datetime import datetime
from time import perf_counter

from outline_generation.outline_generator import generate_outline
from article_generation.article_generator import generate_article
from retrieval.ingest_pipeline import ingest_concept

from utils.file_io import save_text
from utils.experiment_logger import ExperimentLogger
from utils.html_utils import generate_article_html  # <--- IMPORT TỪ ĐÂY

from vector_store.faiss_client import delete_all_vectors
from config import OUTLINES_DIR, ARTICLES_DIR

class WikiPipeline:

    def run(
        self,
        concept,
        experiment_name=None,
        skip_outline=False,
        skip_article=False
    ):
        start_time = datetime.now()
        start_counter = perf_counter()
        print(f"Pipeline started at: {start_time.strftime('%Y-%m-%d %H:%M:%S')}")

        logger = None
        if experiment_name:
            logger = ExperimentLogger(experiment_name)

        filename = concept.replace(" ", "_").lower()

        print(f"Searching documents for: {concept}")
        docs = ingest_concept(concept)
        print("Documents retrieved and stored")

        outline = None
        article = None

        if not skip_outline:
            print("Generating outline")
            outline = generate_outline(concept, docs)
            save_text(OUTLINES_DIR / f"{filename}.txt", outline)
            print("Outline generated")
        else:
            print("Skipping outline generation")

        if not skip_article and outline is not None:
            print("Generating article")
            result = generate_article(concept, outline)
            article = result['article']
            snippets = result['snippets']

            save_text(ARTICLES_DIR / f"{filename}.md", article)

            html_content = generate_article_html(article, snippets)
            
            save_text(ARTICLES_DIR / f"{filename}.html", html_content)

            print("Article generated")
            print(f"HTML article saved to {ARTICLES_DIR / f'{filename}.html'}")
        else:
            print("Skipping article generation")

        print("Cleaning vector database")
        delete_all_vectors()

        if logger:
            logger.save(concept, outline, article)
            print(f"Experiment saved to {logger.path}")

        end_time = datetime.now()
        elapsed_seconds = perf_counter() - start_counter
        print(f"Pipeline finished at: {end_time.strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"Total runtime: {elapsed_seconds:.2f} seconds")