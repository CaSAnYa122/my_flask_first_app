import sqlite3
conn = sqlite3.connect("database.db")
cursor = conn.cursor()
cursor.execute('''CREATE TABLE users(id INTEGER PRIMARY KEY AUTOINCREMENT,
                jina TEXT NOT NULL,simu TEXT NOT NULL)''')
conn.commit()
conn.close()