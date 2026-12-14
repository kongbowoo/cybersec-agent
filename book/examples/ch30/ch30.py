"""Tenant-isolated SQLite memory with provenance, expiry and deletion."""
import sqlite3

def initialize(db: sqlite3.Connection) -> None:
    db.execute("""CREATE TABLE IF NOT EXISTS memory(
        tenant TEXT NOT NULL, key TEXT NOT NULL, value TEXT NOT NULL,
        source TEXT NOT NULL, created_at INTEGER NOT NULL, expires_at INTEGER NOT NULL,
        PRIMARY KEY(tenant,key))""")

def remember(db: sqlite3.Connection, tenant: str, key: str, value: str,
             source: str, now: int, expires: int) -> None:
    fields = (tenant, key, value, source)
    if any(not isinstance(x, str) or not x.strip() for x in fields):
        raise ValueError("tenant, key, value and source must be non-empty")
    if type(now) is not int or type(expires) is not int or expires <= now:
        raise ValueError("expiry must be later than now")
    db.execute("INSERT OR REPLACE INTO memory VALUES(?,?,?,?,?,?)",
               (tenant, key, value, source, now, expires))
    db.commit()

def recall(db: sqlite3.Connection, tenant: str, now: int) -> list[dict]:
    if not isinstance(tenant, str) or not tenant:
        raise ValueError("tenant required")
    if type(now) is not int:
        raise TypeError("now must be an integer timestamp")
    rows = db.execute("""SELECT key,value,source,created_at,expires_at
        FROM memory WHERE tenant=? AND expires_at>? ORDER BY key""",
        (tenant, now)).fetchall()
    return [{"key": r[0], "value": r[1], "source": r[2],
             "created_at": r[3], "expires_at": r[4]} for r in rows]

def delete_memory(db: sqlite3.Connection, tenant: str, key: str) -> bool:
    cursor = db.execute("DELETE FROM memory WHERE tenant=? AND key=?", (tenant, key))
    db.commit()
    return cursor.rowcount > 0

def purge_expired(db: sqlite3.Connection, now: int) -> int:
    if type(now) is not int:
        raise TypeError("now must be an integer timestamp")
    cursor = db.execute("DELETE FROM memory WHERE expires_at<=?", (now,))
    db.commit()
    return cursor.rowcount

if __name__ == "__main__":
    with sqlite3.connect(":memory:") as db:
        initialize(db)
        remember(db, "team-a", "dns-baseline", "100 pps", "simulated telemetry", 100, 200)
        print(recall(db, "team-a", 150))
