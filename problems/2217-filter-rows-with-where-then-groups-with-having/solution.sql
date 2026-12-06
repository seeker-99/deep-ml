-- Repeat buyers by completed orders
SELECT
customer_id,count(*) as completed_orders, sum(amount) as total_spent
from orders
where status = 'completed'
GROUP BY customer_id
having count(*)>=2 and sum(amount)>=100