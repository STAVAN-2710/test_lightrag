"""
Test queries on the first 5 questions from CRAG dataset
Now that we've ingested the corresponding documents
"""

import asyncio
import pandas as pd
from lightrag_module import RAGClient, config


async def test_first_questions():
    """Test first 5 questions with their now-ingested documents"""
    print("=" * 80)
    print("Testing First 5 CRAG Questions")
    print("=" * 80)

    client = RAGClient()
    await client.initialize()

    # Load first 5 questions
    df = pd.read_csv(config.QUESTIONS_FILE)
    sample_questions = df.head(5)

    print(f"\nLoaded {len(sample_questions)} questions\n")

    results = []
    for idx, row in sample_questions.iterrows():
        question = row['query']
        expected = row['answer']

        print(f"{'='*80}")
        print(f"Question {idx+1}: {question}")
        print(f"Expected answer: {expected}")
        print('-' * 80)

        try:
            predicted = await client.query(question, mode="hybrid")

            results.append({
                'question': question,
                'expected': expected,
                'predicted': predicted
            })

            # Show first 300 chars of predicted answer
            preview = predicted[:300] + "..." if len(predicted) > 300 else predicted
            print(f"Predicted answer:\n{preview}\n")

        except Exception as e:
            print(f"Error: {e}\n")
            results.append({
                'question': question,
                'expected': expected,
                'predicted': f"ERROR: {str(e)}"
            })

    await client.cleanup()

    # Save results
    results_df = pd.DataFrame(results)
    output_file = config.RESULTS_DIR / "test_first_5_results.csv"
    results_df.to_csv(output_file, index=False)

    print("\n" + "=" * 80)
    print("Testing Complete!")
    print("=" * 80)
    print(f"Results saved to: {output_file}")
    print("\nSummary:")
    for idx, row in results_df.iterrows():
        match = "✓" if expected.lower() in predicted.lower() or predicted[:50] != "I do not have" else "✗"
        print(f"{match} Q{idx+1}: {row['question'][:60]}...")


if __name__ == "__main__":
    asyncio.run(test_first_questions())
