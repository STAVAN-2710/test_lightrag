"""
Test queries on ingested documents
"""

import asyncio
from lightrag_module import RAGClient


async def test_queries():
    """Test various queries based on ingested documents"""

    print("=" * 80)
    print("Testing LightRAG Queries")
    print("=" * 80)

    client = RAGClient()
    await client.initialize()

    # Test questions based on ingested documents
    test_questions = [
        # About Nvidia (doc ingested)
        "What happened to Nvidia's stock?",

        # About Microsoft dividends (doc ingested)
        "Tell me about Microsoft's dividends",

        # About debt-to-equity ratio (doc ingested)
        "What is the debt-to-equity ratio?",

        # About Academy Awards (doc ingested)
        "What is the Academy Award for Best Supporting Actor?",

        # About Brazil World Cup (doc ingested)
        "How has Brazil performed at the FIFA World Cup?",

        # About Tadashi Hamada (doc ingested)
        "Who is Tadashi Hamada?",
    ]

    for idx, question in enumerate(test_questions, 1):
        print(f"\n{'='*80}")
        print(f"Question {idx}: {question}")
        print('-' * 80)

        try:
            # Try hybrid mode first
            response = await client.query(question, mode="hybrid")
            print(f"Response (hybrid):\n{response}\n")

        except Exception as e:
            print(f"Error: {e}")

    await client.cleanup()

    print("\n" + "=" * 80)
    print("Testing complete!")
    print("=" * 80)


if __name__ == "__main__":
    asyncio.run(test_queries())
