-- 1683 Invalid Tweets
SELECT tweet_id
FROM tweets
WHERE LENGTH(content) > 15;

-- 1729 Find Followers Count
SELECT user_id, COUNT(follower_id) AS followers_count
FROM Followers
GROUP BY user_id
ORDER BY user_id ASC;

-- 2356 Unique Subjects per Teacher (needed help: aggregate error)
SELECT teacher_id, COUNT(DISTINCT subject_id) AS cnt
FROM teacher
GROUP BY teacher_id;

-- 596 Classes With 5+ Students (HAVING)
SELECT class
FROM courses
GROUP BY class
HAVING COUNT(*) >= 5;

-- 1075 Project Employees I
SELECT p.project_id, ROUND(AVG(e.experience_years), 2) AS average_years
FROM project p
JOIN employee e
ON p.employee_id = e.employee_id
GROUP BY p.project_id;

-- 1251 Average Selling Price (needed help: Postgres syntax)
SELECT p.product_id,
       COALESCE(ROUND(SUM(u.units * p.price)::numeric / SUM(u.units), 2), 0) AS average_price
FROM prices p
LEFT JOIN unitssold u
  ON p.product_id = u.product_id
 AND u.purchase_date BETWEEN p.start_date AND p.end_date
GROUP BY p.product_id;