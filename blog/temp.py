import sqlite3


DB_NAME = "blog.db"
conn = sqlite3.connect(DB_NAME)
conn.row_factory = sqlite3.Row

conn.executemany("""
            INSERT INTO sections (name, slug)
            VALUES (?, ?)""",
                 [("Топ 10 сучасних гравців", "top-10-modern-players"),
                  ("Найкращі команди", "best_teams"),
                  ("Цікаві новини","Interesting News")
                  ],
                 )
conn.commit()
conn.close()
