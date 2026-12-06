with filtered as (
    SELECT user_id, visit_date
    from visits
    where visit_date < current_date
),
ranked AS (
    SELECT user_id,
           visit_date,
           visit_date - 
           (ROW_NUMBER() OVER (
               PARTITION BY user_id
               ORDER BY visit_date
           ))::int AS grp
    FROM filtered
),
streaks AS (
    SELECT user_id, COUNT(*) AS streak_length
    FROM ranked
    GROUP BY user_id, grp
),
longest AS (
    SELECT user_id,
           MAX(streak_length) AS longest_streak
    FROM streaks
    GROUP BY user_id
)

SELECT user_id, longest_streak
from longest
ORDER BY longest_streak DESC, user_id ASC
LIMIT 100;