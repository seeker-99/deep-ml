-- your query
WITH cte AS ( SELECT user_id, visit_date, LAG(visit_date) OVER (PARTITION BY user_id ORDER BY visit_date) AS prev_date FROM visits WHERE visit_date<CURRENT_DATE ), 

cte2 AS ( SELECT *, CASE WHEN visit_date - prev_date = 1 THEN 1 ELSE 0 END AS consecutive FROM cte ),

cte3 AS ( SELECT *, SUM(CASE WHEN consecutive = 0 THEN 1 ELSE 0 END) OVER (PARTITION BY user_id ORDER BY visit_date) AS grp FROM cte2 ), 

cte4 AS ( SELECT user_id, grp, COUNT(*) AS streak_length FROM cte3 GROUP BY user_id, grp ) 

SELECT user_id, MAX(streak_length) AS longest_streak FROM cte4 GROUP BY user_id ORDER BY longest_streak DESC, user_id ASC LIMIT 100;
