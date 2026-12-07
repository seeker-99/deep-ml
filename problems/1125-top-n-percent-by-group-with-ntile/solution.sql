WITH ranked AS (
    SELECT
        region,
        amount,
        NTILE(4) OVER (
            PARTITION BY region
            ORDER BY amount DESC
        ) AS quartile
    FROM sales
)
SELECT
    region,
    amount
FROM ranked
WHERE quartile = 1
ORDER BY region ASC;