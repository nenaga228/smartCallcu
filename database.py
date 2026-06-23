import sqlite3

class CalculatorDB:
    def __init__(self, db_name="calculator.db"):
        self.conn = sqlite3.connect(db_name)
        self.create_tables()

    def create_tables(self):
        cursor = self.conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL
            )
        ''')
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER,
                expression TEXT NOT NULL,
                result TEXT NOT NULL,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY(user_id) REFERENCES users(id)
            )
        ''')
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS favorites (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER,
                function_expr TEXT NOT NULL,
                FOREIGN KEY(user_id) REFERENCES users(id)
            )
        ''')
        cursor.execute("INSERT OR IGNORE INTO users (id, username) VALUES (1, 'DefaultUser')")
        self.conn.commit()

    def add_history(self, user_id, expression, result):
        cursor = self.conn.cursor()
        cursor.execute("INSERT INTO history (user_id, expression, result) VALUES (?, ?, ?)", 
                    (user_id, expression, result))
        self.conn.commit()

    def get_history(self, user_id):
        cursor = self.conn.cursor()
        cursor.execute("SELECT expression, result, timestamp FROM history WHERE user_id = ? ORDER BY id DESC LIMIT 20", (user_id,))
        return cursor.fetchall()

    def add_favorite(self, user_id, function_expr):
        cursor = self.conn.cursor()
        cursor.execute("INSERT INTO favorites (user_id, function_expr) VALUES (?, ?)", (user_id, function_expr))
        self.conn.commit()

    def get_favorites(self, user_id):
        cursor = self.conn.cursor()
        cursor.execute("SELECT function_expr FROM favorites WHERE user_id = ?", (user_id,))
        return [row[0] for row in cursor.fetchall()]

    def close(self):
        self.conn.close()