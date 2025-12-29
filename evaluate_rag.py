"""
RAG Evaluation Script

Queries LightRAG with questions from the CRAG dataset and evaluates results.
"""

import asyncio
import time
import pandas as pd
from lightrag_module import RAGClient, config


async def evaluate_questions():
    """Main function to evaluate RAG on questions"""
    print("=" * 80)
    print("LightRAG Evaluation")
    print("=" * 80)

    config.validate_config()

    client = RAGClient()
    await client.initialize()

    print(f"\nLoading questions from {config.QUESTIONS_FILE}")
    df = pd.read_csv(config.QUESTIONS_FILE)
    total_questions = len(df)

    print(f"Loaded {total_questions} questions")
    print("Starting evaluation...\n")

    start_time = time.time()
    results = []

    for idx, row in df.iterrows():
        try:
            question = row['query']
            expected_answer = row['answer']
            interaction_id = row['interaction_id']
            domain = row.get('domain', '')
            question_type = row.get('question_type', '')

            predicted_answer = await client.query(question, mode="hybrid")

            results.append({
                'interaction_id': interaction_id,
                'query': question,
                'expected_answer': expected_answer,
                'predicted_answer': predicted_answer,
                'domain': domain,
                'question_type': question_type
            })

            if (idx + 1) % 10 == 0:
                elapsed = time.time() - start_time
                rate = (idx + 1) / elapsed if elapsed > 0 else 0
                remaining = (total_questions - idx - 1) / rate if rate > 0 else 0
                print(f"Processed {idx + 1}/{total_questions} questions "
                      f"- Est. remaining: {remaining/60:.1f} minutes")

        except Exception as e:
            print(f"Error processing question {idx + 1}: {e}")
            results.append({
                'interaction_id': row.get('interaction_id', ''),
                'query': row.get('query', ''),
                'expected_answer': row.get('answer', ''),
                'predicted_answer': f"ERROR: {str(e)}",
                'domain': row.get('domain', ''),
                'question_type': row.get('question_type', '')
            })

    await client.cleanup()

    results_df = pd.DataFrame(results)
    output_file = config.RESULTS_DIR / "evaluation_results.csv"
    results_df.to_csv(output_file, index=False)

    elapsed_time = time.time() - start_time
    hours = int(elapsed_time // 3600)
    minutes = int((elapsed_time % 3600) // 60)
    seconds = int(elapsed_time % 60)

    print("\n" + "=" * 80)
    print("Evaluation Complete!")
    print("=" * 80)
    print(f"Total questions processed: {total_questions}")
    print(f"Results saved to: {output_file}")
    print(f"Time taken: {hours}h {minutes}m {seconds}s")
    print("=" * 80)

    print("\nSample Results (first 3 rows):")
    print(results_df[['query', 'expected_answer', 'predicted_answer']].head(3).to_string())


if __name__ == "__main__":
    asyncio.run(evaluate_questions())
