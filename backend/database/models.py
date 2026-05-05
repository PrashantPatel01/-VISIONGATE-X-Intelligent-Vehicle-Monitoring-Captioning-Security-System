import sqlite3

def init_db():
    conn = sqlite3.connect('visiongate.db')
    conn.execute('''CREATE TABLE IF NOT EXISTS logs (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        vehicle_type TEXT,
                        helmet TEXT,
                        plate TEXT,
                        caption TEXT,
                        timestamp TEXT)''')
    conn.close()

def add_log(data):
    conn = sqlite3.connect('visiongate.db')
    conn.execute("INSERT INTO logs (vehicle_type,helmet,plate,caption,timestamp) VALUES (?,?,?,?,?)",
                 (data['vehicle_type'], data['helmet'], data['plate'], data['caption'], data['timestamp']))
    conn.commit()
    conn.close()

def get_logs():
    conn = sqlite3.connect('visiongate.db')
    cur = conn.cursor()
    cur.execute("SELECT * FROM logs ORDER BY id DESC")
    rows = cur.fetchall()
    conn.close()
    return [{"id": r[0], "vehicle_type": r[1], "helmet": r[2],
             "plate": r[3], "caption": r[4], "timestamp": r[5]} for r in rows]
