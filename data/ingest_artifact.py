#!/usr/bin/env python3
"""Ingest a downloaded Accio artifact or screenshot into the structured project folder + SQLite DB.

Usage:
  python data/ingest_artifact.py artifact <src_file> <category> "<description>" "<source>" [dest_subdir]
  python data/ingest_artifact.py screenshot <src_file> <url> "<title>" "<description>"
"""
import hashlib, os, shutil, sqlite3, sys
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB = os.path.join(ROOT, "data", "germany_research.db")

def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()

def main():
    kind = sys.argv[1]
    con = sqlite3.connect(DB)
    cur = con.cursor()
    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    if kind == "artifact":
        src, category, desc, source = sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5]
        sub = sys.argv[6] if len(sys.argv) > 6 else "accio-deliverables"
        dest_dir = os.path.join(ROOT, sub)
        os.makedirs(dest_dir, exist_ok=True)
        fn = os.path.basename(src)
        dest = os.path.join(dest_dir, fn)
        if os.path.abspath(src) != os.path.abspath(dest):
            shutil.copy2(src, dest)
        rel = os.path.relpath(dest, ROOT)
        cur.execute("SELECT id FROM artifacts WHERE path=?", (rel,))
        row = cur.fetchone()
        if row:
            cur.execute("UPDATE artifacts SET category=?, description=?, source=?, bytes=?, sha256=?, created_at=? WHERE id=?",
                        (category, desc, source, os.path.getsize(dest), sha256(dest), now, row[0]))
            action = "updated"
        else:
            cur.execute("INSERT INTO artifacts(filename,path,category,description,source,bytes,sha256,created_at) VALUES (?,?,?,?,?,?,?,?)",
                        (fn, rel, category, desc, source, os.path.getsize(dest), sha256(dest), now))
            action = "inserted"
        print(action, rel, os.path.getsize(dest), sha256(dest))
    elif kind == "screenshot":
        src, url, title, desc = sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5]
        dest_dir = os.path.join(ROOT, "screenshots")
        os.makedirs(dest_dir, exist_ok=True)
        fn = os.path.basename(src)
        dest = os.path.join(dest_dir, fn)
        if os.path.abspath(src) != os.path.abspath(dest):
            shutil.copy2(src, dest)
        rel = os.path.relpath(dest, ROOT)
        cur.execute("SELECT id FROM screenshots WHERE path=?", (rel,))
        row = cur.fetchone()
        if row:
            cur.execute("UPDATE screenshots SET url=?, title=?, description=?, captured_at=?, bytes=? WHERE id=?",
                        (url, title, desc, now, os.path.getsize(dest), row[0]))
            action = "updated"
        else:
            cur.execute("INSERT INTO screenshots(filename,path,url,title,description,captured_at,bytes) VALUES (?,?,?,?,?,?,?)",
                        (fn, rel, url, title, desc, now, os.path.getsize(dest)))
            action = "inserted"
        print(action, rel, os.path.getsize(dest))
    else:
        print("unknown kind", kind)
        sys.exit(1)
    con.commit()
    con.close()

if __name__ == "__main__":
    main()
