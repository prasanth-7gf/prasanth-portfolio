import sqlite3

events = [("oven-1", 210), ("oven-2", 220), ("oven-1", 210)]
with sqlite3.connect("pizza-replay.db") as db:
    db.execute("CREATE TABLE IF NOT EXISTS readings (event_id TEXT PRIMARY KEY, oven_c INTEGER)")
    for event_id, oven_c in events:
        with db:
            result = db.execute("INSERT INTO readings VALUES (?, ?) ON CONFLICT(event_id) DO NOTHING",
                                (event_id, oven_c))
        print(f"{event_id}: {'stored' if result.rowcount else 'already stored'}")
    count = db.execute("SELECT COUNT(*) FROM readings").fetchone()[0]
    print(f"Unique readings: {count}")
