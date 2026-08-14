QUERIES = {
    "movie_by_id": """
        MATCH (m:Movie {movieId: $movie_id})
        RETURN
            m.movieId AS movie_id,
            m.title AS title,
            m.genres AS genres
    """,

    "user_ratings": """
        MATCH (u:User {userId: $user_id})-[r:RATED]->(m:Movie)
        RETURN
            m.movieId AS movie_id,
            m.title AS title,
            r.rating AS rating
        ORDER BY r.rating DESC
    """,

    "movie_ratings": """
        MATCH (m:Movie {movieId: $movie_id})<-[r:RATED]-(u:User)
        RETURN
            u.userId AS user_id,
            r.rating AS rating
        ORDER BY r.rating DESC
    """,

    "top_rated_movies": """
        MATCH (m:Movie)<-[r:RATED]-()
        WITH
            m,
            avg(r.rating) AS avg_rating,
            count(r) AS rating_count
        WHERE rating_count >= 10
        RETURN
            m.movieId AS movie_id,
            m.title AS title,
            avg_rating,
            rating_count
        ORDER BY avg_rating DESC
        LIMIT 10
    """,

    "user_recommendations": """
        MATCH (u:User {userId: $user_id})-[r:RATED]->(m:Movie)
        WHERE r.rating >= 4.0
        RETURN
            m.movieId AS movie_id,
            m.title AS title,
            r.rating AS rating
        ORDER BY r.rating DESC
        LIMIT 10
    """
}