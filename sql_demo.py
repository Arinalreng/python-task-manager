import sqlite3

# Создаем учебную БД в памяти
conn = sqlite3.connect(':memory:')
cursor = conn.cursor()
cursor.execute("CREATE TABLE users (id INTEGER, name TEXT)")
cursor.execute("INSERT INTO users VALUES (1, 'Алиса')")
cursor.execute("INSERT INTO users VALUES (2, 'Боб')")

# БЕЗОПАСНЫЙ запрос (параметризованный)
username = "Алиса"
cursor.execute("SELECT name FROM users WHERE name = ?", (username,))
print("Результат безопасного запроса:", cursor.fetchall())

# Попытка SQL-инъекции
hacker_input = "Алиса' OR '1'='1"
cursor.execute("SELECT name FROM users WHERE name = ?", (hacker_input,))
print("Результат при попытке инъекции:", cursor.fetchall())
conn.close()