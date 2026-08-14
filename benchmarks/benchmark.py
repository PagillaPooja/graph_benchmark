import time
import statistics

from config.database import driver
from benchmarks.queries import QUERIES


PARAMS = {
    "movie_by_id": {"movie_id": 1},
    "user_ratings": {"user_id": 1},
    "movie_ratings": {"movie_id": 1},
    "top_rated_movies": {},
    "user_recommendations": {"user_id": 1},
}


def run_benchmark(query_name, iterations=20):
    query = QUERIES[query_name]
    params = PARAMS.get(query_name, {})

    times = []

    with driver.session() as session:

        # Warm-up
        session.run(query, **params).consume()

        # Benchmark
        for _ in range(iterations):
            start = time.perf_counter()

            session.run(query, **params).consume()

            end = time.perf_counter()

            elapsed_ms = (end - start) * 1000
            times.append(elapsed_ms)

    times.sort()

    p50 = statistics.median(times)

    p95_index = max(0, int(len(times) * 0.95) - 1)
    p95 = times[p95_index]

    return p50, p95


def main():
    print("================================")
    print("CognoDB Benchmark")
    print("================================")

    results = []

    try:
        for query_name in QUERIES:

            print(f"\nRunning: {query_name}")

            try:
                p50, p95 = run_benchmark(query_name)

                print(f"p50: {p50:.2f} ms")
                print(f"p95: {p95:.2f} ms")

                results.append({
                    "query": query_name,
                    "p50": p50,
                    "p95": p95,
                    "status": "SUCCESS"
                })

            except Exception as e:
                print(f"FAILED: {e}")

                results.append({
                    "query": query_name,
                    "p50": None,
                    "p95": None,
                    "status": "FAILED"
                })

        print("\n================================")
        print("BENCHMARK RESULTS")
        print("================================")

        for result in results:
            if result["status"] == "SUCCESS":
                print(
                    f'{result["query"]}: '
                    f'p50={result["p50"]:.2f} ms, '
                    f'p95={result["p95"]:.2f} ms'
                )
            else:
                print(f'{result["query"]}: FAILED')

        print("\n================================")
        print("BENCHMARK COMPLETED")
        print("================================")

    finally:
        driver.close()


if __name__ == "__main__":
    main()