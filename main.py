import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "src"))

from pipeline.pipeline_runner import WikiPipeline


def main():

    parser = argparse.ArgumentParser()

    parser.add_argument("--concept", required=True)
    parser.add_argument("--exp", default=None)

    parser.add_argument(
        "--skip-outline",
        action="store_true",
        help="Only run search/ingestion step"
    )

    parser.add_argument(
        "--skip-article",
        action="store_true",
        help="Run search + outline but skip article generation"
    )

    args = parser.parse_args()

    pipeline = WikiPipeline()

    pipeline.run(
        concept=args.concept,
        experiment_name=args.exp,
        skip_outline=args.skip_outline,
        skip_article=args.skip_article
    )


if __name__ == "__main__":
    main()