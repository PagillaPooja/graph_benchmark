import matplotlib.pyplot as plt


queries = [
    "movie_by_id",
    "user_ratings",
    "movie_ratings",
    "top_rated_movies",
    "user_recommendations"
]

p50 = [
    400.17,
    369.14,
    392.29,
    1531.82,
    411.91
]

p95 = [
    623.72,
    736.65,
    647.42,
    1697.42,
    708.47
]

x = range(len(queries))

plt.figure(figsize=(12, 6))

plt.plot(x, p50, marker="o", label="p50")
plt.plot(x, p95, marker="o", label="p95")

plt.xticks(x, queries, rotation=20)
plt.ylabel("Latency (ms)")
plt.xlabel("Query")
plt.title("CognoDB Query Performance")
plt.legend()
plt.tight_layout()

plt.savefig("benchmarks/benchmark_results.png", dpi=300)

plt.show()

print("Chart created successfully!")
print("Saved as benchmarks/benchmark_results.png")