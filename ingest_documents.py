"""
Document Ingestion Script

Processes all documents from data/documents/knowledge_base/ and inserts them into LightRAG.
"""

import asyncio
import time
from pathlib import Path
from lightrag_module import RAGClient, config


async def ingest_documents():
    """Main function to ingest all documents"""
    print("=" * 80)
    print("LightRAG Document Ingestion")
    print("=" * 80)

    config.validate_config()

    client = RAGClient()
    await client.initialize()

    doc_files = list(config.DOCUMENTS_DIR.glob("*.txt"))
    total_docs = len(doc_files)

    print(f"\nFound {total_docs} documents to process")
    print("Starting ingestion...\n")

    start_time = time.time()
    successful = 0
    errors = 0

    for idx, doc_path in enumerate(doc_files, 1):
        try:
            with open(doc_path, 'r', encoding='utf-8') as f:
                text = f.read().strip()

            if text:
                await client.insert_document(text)
                successful += 1
            else:
                print(f"Warning: Empty document {doc_path.name}")
                errors += 1

            if idx % 100 == 0:
                elapsed = time.time() - start_time
                rate = idx / elapsed
                remaining = (total_docs - idx) / rate if rate > 0 else 0
                print(f"Processed {idx}/{total_docs} documents "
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
    print(f"Total documents processed: {total_docs}")
    print(f"Successful: {successful}")
    print(f"Errors: {errors}")
    print(f"Time taken: {hours}h {minutes}m {seconds}s")
    print("=" * 80)


if __name__ == "__main__":
    asyncio.run(ingest_documents())
