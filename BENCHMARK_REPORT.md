# CognoDB Graph Benchmark Report

## 1. Project Overview

This project benchmarks graph queries using CognoDB and the MovieLens dataset.

## 2. Dataset

MovieLens dataset was loaded into CognoDB.

The graph contains:

- Movie nodes
- User nodes
- RATED relationships
- TAGGED relationships

The dataset inspection reported:

- Movies: 9,742
- Rating relationships: 100,836

## 3. Benchmark Queries

Five queries were benchmarked:

1. movie_by_id
2. user_ratings
3. movie_ratings
4. top_rated_movies
5. user_recommendations

Each query was executed repeatedly and p50 and p95 latency were recorded.

## 4. Final Benchmark Results

| Query | p50 (ms) | p95 (ms) |
|---|---:|---:|
| movie_by_id | 400.17 | 623.72 |
| user_ratings | 369.14 | 736.65 |
| movie_ratings | 392.29 | 647.42 |
| top_rated_movies | 1531.82 | 1697.42 |
| user_recommendations | 411.91 | 708.47 |

## 5. Query Validation

The top_rated_movies query was successfully executed and returned 10 movies.

The first result was:

Secrets & Lies (1996)

Average rating: 4.59

Number of ratings: 11

## 6. Database Optimization

Indexes were created for:

- Movie.movieId
- User.userId

The benchmark was rerun after index creation.

The results showed normal run-to-run variation and did not demonstrate a large overall performance improvement from these indexes.

## 7. Performance Observation

The slowest benchmark query was:

top_rated_movies

Final latency:

- p50: 1531.82 ms
- p95: 1697.42 ms

This query performs aggregation and sorting over rating relationships, making it the main candidate for future optimization.

## 8. Conclusion

The CognoDB graph benchmark was successfully implemented.

The project demonstrates:

- Dataset loading
- Graph data modeling
- Query execution
- Query validation
- Database indexing
- Benchmarking
- p50 and p95 latency measurement

The benchmark results provide a baseline for future query optimization.

# CognoDB Benchmark Report

## 1. Objective

The objective of this project is to evaluate graph query performance using CognoDB with the MovieLens dataset.

## 2. Dataset

The loaded dataset contains:

- Movies: 9,742
- Users: 610
- Ratings: 100,836
- Tags: 3,683

## 3. Graph Model

The data is represented using:

(User)-[:RATED]->(Movie)

(User)-[:TAGGED]->(Movie)

## 4. Benchmark Queries

The following queries were tested:

1. movie_by_id
2. user_ratings
3. movie_ratings
4. top_rated_movies
5. user_recommendations

## 5. Performance Results

| Query | p50 (ms) | p95 (ms) |
|---|---:|---:|
| movie_by_id | 400.17 | 623.72 |
| user_ratings | 369.14 | 736.65 |
| movie_ratings | 392.29 | 647.42 |
| top_rated_movies | 1531.82 | 1697.42 |
| user_recommendations | 411.91 | 708.47 |

## 6. Performance Chart

![CognoDB Query Performance](benchmarks/benchmark_results.png)

## 7. Query Profiling

The `top_rated_movies` query was profiled successfully.

The query returned 10 movies and was checked for correctness.

## 8. Observations

The `top_rated_movies` query has the highest latency.

Its measured performance was:

- p50: 1531.82 ms
- p95: 1697.42 ms

The other queries were approximately 369–412 ms at p50.

Therefore, `top_rated_movies` is the main performance bottleneck in the current benchmark.

## 9. Conclusion

The benchmark successfully demonstrated graph data loading, Cypher query execution, query profiling, and latency measurement using CognoDB.

The benchmark results provide a baseline for future query optimization and performance improvements.