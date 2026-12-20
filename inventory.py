"""SQLite-backed inventory for a fictional data center."""
import argparse
import sqlite3
from contextlib import closing

STATUSES = ("stock", "deployed", "repair", "retired")

def connect(path):
    db = sqlite3.connect(path)
    db.execute("""CREATE TABLE IF NOT EXISTS assets (
        tag TEXT PRIMARY KEY, kind TEXT NOT NULL, rack TEXT NOT NULL,
        status TEXT NOT NULL CHECK(status IN ('stock','deployed','repair','retired'))
    )""")
    return db

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--db", default="inventory.db")
    sub = p.add_subparsers(dest="command", required=True)
    add = sub.add_parser("add")
    add.add_argument("tag")
    add.add_argument("kind")
    add.add_argument("rack")
    add.add_argument("--status", choices=STATUSES, default="stock")
    update = sub.add_parser("update")
    update.add_argument("tag")
    update.add_argument("status", choices=STATUSES)
    sub.add_parser("list")
    sub.add_parser("summary")
    args = p.parse_args()
    with closing(connect(args.db)) as db, db:
        if args.command == "add":
            try:
                db.execute("INSERT INTO assets VALUES (?,?,?,?)",
                           (args.tag.upper(), args.kind, args.rack, args.status))
            except sqlite3.IntegrityError:
                p.exit(2, "Asset tag already exists.\n")
            print("Asset registered.")
        elif args.command == "update":
            result = db.execute("UPDATE assets SET status=? WHERE tag=?",
                                (args.status, args.tag.upper()))
            if not result.rowcount:
                p.exit(2, "Asset not found.\n")
            print("Status updated.")
        elif args.command == "list":
            print("TAG | TYPE | RACK | STATUS")
            for row in db.execute("SELECT * FROM assets ORDER BY tag"):
                print(" | ".join(row))
        else:
            for status, count in db.execute(
                "SELECT status,COUNT(*) FROM assets GROUP BY status ORDER BY status"):
                print(f"{status}: {count}")

if __name__ == "__main__":
    main()
