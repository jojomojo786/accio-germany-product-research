#!/usr/bin/env python3
"""Update the accio_tasks log in germany_research.db.

Usage:
  python data/log_task.py add "<task name>" "<prompt summary>" "<status>" "<started>" "<finished or ''>" "<artifacts>" "<credits note>"
  python data/log_task.py finish <id> "<finished>" "<artifacts>" "<credits note>"
"""
import os, sqlite3, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB = os.path.join(ROOT, "data", "germany_research.db")

def main():
    con = sqlite3.connect(DB); cur = con.cursor()
    if sys.argv[1] == "add":
        _, _, name, prompt, status, started, finished, arts, credits = sys.argv[:9]
        cur.execute("INSERT INTO accio_tasks(task_name,model,prompt_summary,status,started_at,finished_at,artifacts,credits_note) VALUES (?,?,?,?,?,?,?,?)",
                    (name, "Claude Opus 5.5", prompt, status, started, finished or None, arts, credits))
        print("added task id", cur.lastrowid)
    elif sys.argv[1] == "finish":
        _, _, tid, finished, arts, credits = sys.argv[:7]
        cur.execute("UPDATE accio_tasks SET status='completed', finished_at=?, artifacts=?, credits_note=? WHERE id=?", (finished, arts, credits, int(tid)))
        print("updated task", tid)
    con.commit(); con.close()

if __name__ == "__main__":
    main()
