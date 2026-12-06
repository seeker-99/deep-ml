-- your query
WITH salary_rank AS (
    SELECT salary,
           DENSE_RANK() OVER (ORDER BY salary desc) AS rnk
    FROM employee
    WHERE salary IS NOT NULL
)
SELECT DISTINCT salary
FROM salary_rank
WHERE rnk = 3;