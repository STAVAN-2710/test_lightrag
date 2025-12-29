"""
Quick test script to verify LightRAG integration works
"""

import asyncio
from pathlib import Path
from lightrag_module import RAGClient, config


async def test_lightrag():
    """Test LightRAG with a small sample"""
    print("=" * 80)
    print("LightRAG Integration Test")
    print("=" * 80)

    client = RAGClient()
    await client.initialize()

    # Test with 3 sample documents
    doc_files = list(config.DOCUMENTS_DIR.glob("*.txt"))[:3]
    print(f"\nTesting with {len(doc_files)} sample documents:")

    for idx, doc_path in enumerate(doc_files, 1):
        print(f"  {idx}. {doc_path.name}")
        with open(doc_path, 'r', encoding='utf-8') as f:
            text = f.read().strip()

        await client.insert_document(text)
        print(f"     ✓ Inserted successfully")

    # Test query
    print("\nTesting query...")
    test_question = "What is Denzel Washington known for?"
    response = await client.query(test_question, mode="hybrid")

    print(f"\nQuestion: {test_question}")
    print(f"Response: {response[:200]}...")

    await client.cleanup()

    print("\n" + "=" * 80)
    print("Test completed successfully!")
    print("=" * 80)
    print("\nNext steps:")
    print("1. Run full ingestion: uv run python ingest_documents.py")
    print("2. Run evaluation: uv run python evaluate_rag.py")
    print("3. Or use Jupyter notebook: uv run jupyter notebook lightrag_demo.ipynb")


if __name__ == "__main__":
    asyncio.run(test_lightrag())
