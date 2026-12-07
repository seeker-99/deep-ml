-- your query
SELECT
day, amount,
SUM(amount) over (ORDER BY day ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW ) as running_total, 
AVG(amount) over (ORDER BY day ROWS BETWEEN 2 PRECEDING AND CURRENT ROW ) as moving_avg
from sales
order by day