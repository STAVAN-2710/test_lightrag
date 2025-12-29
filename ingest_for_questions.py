"""
Ingest only documents needed for specific questions

This script reads questions from the CSV and ingests only their corresponding documents.
"""

import asyncio
import time
import pandas as pd
from pathlib import Path
from lightrag_module import RAGClient, config


async def ingest_documents_for_questions(num_questions=10):
    """Ingest documents for first N questions"""
    print("=" * 80)
    print(f"Ingesting Documents for First {num_questions} Questions")
    print("=" * 80)

    config.validate_config()

    # Load questions
    print(f"\nLoading questions from {config.QUESTIONS_FILE}")
    df = pd.read_csv(config.QUESTIONS_FILE)
    questions = df.head(num_questions)

    print(f"Processing {len(questions)} questions\n")

    # Collect unique interaction IDs
    interaction_ids = questions['interaction_id'].unique()
    print(f"Found {len(interaction_ids)} unique interaction IDs")

    # Find all documents for these interaction IDs
    documents_to_ingest = []
    for interaction_id in interaction_ids:
        # Find all documents matching this interaction_id
        matching_docs = list(config.DOCUMENTS_DIR.glob(f"{interaction_id}_*.txt"))
        documents_to_ingest.extend(matching_docs)

    print(f"\nFound {len(documents_to_ingest)} documents to ingest")
    print("Starting ingestion...\n")

    client = RAGClient()
    await client.initialize()

    start_time = time.time()
    successful = 0
    errors = 0

    for idx, doc_path in enumerate(documents_to_ingest, 1):
        try:
            with open(doc_path, 'r', encoding='utf-8') as f:
                text = f.read().strip()

            if text:
                await client.insert_document(text)
                successful += 1
            else:
                print(f"Warning: Empty document {doc_path.name}")
                errors += 1

            if idx % 10 == 0:
                elapsed = time.time() - start_time
                rate = idx / elapsed if elapsed > 0 else 0
                remaining = (len(documents_to_ingest) - idx) / rate if rate > 0 else 0
                print(f"Processed {idx}/{len(documents_to_ingest)} documents "
                      f"({successful} successful, {errors} errors) "
                      f"- Est. remaining: {remaining/60:.1f} minutes")

        except Exception as e:
            print(f"Error processing {doc_path.name}: {e}")
            errors += 1

    await client.cleanup()

    elapsed_time = time.time() - start_time
    hours = int(elapsed_time // 3600)
    minutes = int((elapsed_time % 3600) // 60)
    seconds = int(elapsed_time % 60)

    print("\n" + "=" * 80)
    print("Ingestion Complete!")
    print("=" * 80)
    print(f"Questions processed: {len(questions)}")
    print(f"Documents ingested: {successful}")
    print(f"Errors: {errors}")
    print(f"Time taken: {hours}h {minutes}m {seconds}s")
    print("=" * 80)

    # Show sample questions
    print("\nSample questions you can now query:")
    for idx, row in questions.head(5).iterrows():
        print(f"{idx + 1}. {row['query']}")
        print(f"   Expected: {row['answer']}\n")


if __name__ == "__main__":
    import sys

    # Allow specifying number of questions as command line argument
    num_questions = int(sys.argv[1]) if len(sys.argv) > 1 else 10

    asyncio.run(ingest_documents_for_questions(num_questions))
