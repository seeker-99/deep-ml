SELECT
    MIN(id) AS min_id,
    email
FROM person
GROUP BY email
ORDER BY min_id;