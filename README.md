# CognoDB Graph Benchmark

## 1. Project Overview

This project evaluates the performance of graph-based queries using **CognoDB**.

The project loads the MovieLens dataset into CognoDB as a graph and measures the execution latency of several common graph queries.

The main goals are:

- Load MovieLens data into CognoDB.
- Create a graph containing movies, users, ratings, and tags.
- Verify that the data was loaded correctly.
- Execute representative graph queries.
- Measure query performance using p50 and p95 latency.
- Identify the slowest query and investigate its execution.
- Generate a performance visualization.

---

## 2. Dataset

The project uses the MovieLens dataset.

The dataset contains:

| Data | Count |
|---|---:|
| Movies | 9,742 |
| Users | 610 |
| Ratings | 100,836 |
| Tags | 3,682 |

The dataset files are stored in the `dataset/` directory.

```text
dataset/
├── movies.csv
├── ratings.csv
├── tags.csv
└── links.csv