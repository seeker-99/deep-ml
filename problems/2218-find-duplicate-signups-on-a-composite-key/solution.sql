-- Duplicated (email, signup_date) keys
SELECT
email, signup_date, count(*) as copies, count(*) -1 as extra_rows
FROM signups
group by email, signup_date
having count(*)>=2