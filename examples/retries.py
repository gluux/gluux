"""Run with Python 3.9+. Uses only an in-memory database."""
import sqlite3


def open_ticket(db, caller, key, subject):
    with db:
        db.execute(
            """INSERT INTO tickets(caller, request_key, subject) VALUES (?, ?, ?)
               ON CONFLICT(caller, request_key) DO NOTHING""",
            (caller, key, subject),
        )
        ticket, original = db.execute(
            "SELECT id, subject FROM tickets WHERE caller = ? AND request_key = ?",
            (caller, key),
        ).fetchone()
        if original != subject:
            raise ValueError("same key, different subject")
        return ticket


def create_schema(connection):
    connection.execute("""
        CREATE TABLE tickets (
            id INTEGER PRIMARY KEY,
            caller TEXT NOT NULL,
            request_key TEXT NOT NULL,
            subject TEXT NOT NULL,
            UNIQUE(caller, request_key)
        )
    """)


if __name__ == "__main__":
    connection = sqlite3.connect(":memory:")
    create_schema(connection)
    first = open_ticket(connection, "alice", "r7", "Missing parcel")
    # Simulate a lost response. The caller still has the original request key.
    retry = open_ticket(connection, "alice", "r7", "Missing parcel")
    assert first == retry
    print(f"first = {first}, retry = {retry}")
    try:
        open_ticket(connection, "alice", "r7", "Wrong address")
    except ValueError as error:
        print(f"conflict: {error}")
    else:
        raise AssertionError("changed payload was accepted")
    other = open_ticket(connection, "bob", "r7", "Missing parcel")
    assert other != first
    count = connection.execute("SELECT COUNT(*) FROM tickets").fetchone()[0]
    assert count == 2
    print(f"tickets across both callers = {count}")
    connection.close()
