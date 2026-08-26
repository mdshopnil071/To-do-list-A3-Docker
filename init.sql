CREATE TABLE IF NOT EXISTS tasks (
    id SERIAL PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    done BOOLEAN DEFAULT FALSE
);

INSERT INTO tasks (title, done) 
SELECT 'Learn Docker Compose', FALSE 
WHERE NOT EXISTS (SELECT 1 FROM tasks);

INSERT INTO tasks (title, done) 
SELECT 'Connect Postgres Container', FALSE 
WHERE NOT EXISTS (SELECT 1 FROM tasks);

INSERT INTO tasks (title, done) 
SELECT 'Verify Data Persistence', FALSE 
WHERE NOT EXISTS (SELECT 1 FROM tasks);