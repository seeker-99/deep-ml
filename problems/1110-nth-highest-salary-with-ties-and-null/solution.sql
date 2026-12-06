-- your query
SELECT DISTINCT salary
from employee
where salary IS NOT NULL
ORDER BY salary DESC
limit 1 offset 2
-- order by emp_id desc
