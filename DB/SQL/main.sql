SELECT * FROM tasks WHERE user_id = 3;

SELECT * FROM tasks
WHERE status_id = (SELECT id FROM status WHERE name = 'new');

UPDATE tasks
SET status_id = (SELECT id FROM status WHERE name = 'in progress')
WHERE id = 5;

SELECT * FROM users
WHERE id NOT IN (SELECT DISTINCT user_id FROM tasks);

INSERT INTO tasks (title, description, status_id, user_id)
VALUES ('Prepare report', 'Monthly analytics summary',
        (SELECT id FROM status WHERE name='new'), 2);

SELECT * FROM tasks
WHERE status_id != (SELECT id FROM status WHERE name='completed');

DELETE FROM tasks WHERE id = 10;

SELECT * FROM users WHERE email LIKE '%@example.com';

UPDATE users SET fullname = 'John Updated' WHERE id = 4;

SELECT s.name AS status, COUNT(t.id) AS total_tasks
FROM status s
LEFT JOIN tasks t ON t.status_id = s.id
GROUP BY s.name;

SELECT t.title, u.fullname, u.email
FROM tasks t
JOIN users u ON t.user_id = u.id
WHERE u.email LIKE '%@example.com';

SELECT * FROM tasks WHERE description IS NULL;

SELECT u.fullname, t.title
FROM users u
INNER JOIN tasks t ON u.id = t.user_id
INNER JOIN status s ON t.status_id = s.id
WHERE s.name = 'in progress';

SELECT u.fullname, COUNT(t.id) AS total_tasks
FROM users u
LEFT JOIN tasks t ON u.id = t.user_id
GROUP BY u.id, u.fullname;
