# queue/storage.py
import json, os

STORAGE_FILE = "jobs.json"
DLQ_FILE = "dlq.json"

def load_jobs():
    if not os.path.exists(STORAGE_FILE):
        return []
    with open(STORAGE_FILE, "r") as f:
        return json.load(f)

def save_jobs(jobs):
    with open(STORAGE_FILE, "w") as f:
        json.dump(jobs, f, indent=4)

def load_dlq():
    if not os.path.exists(DLQ_FILE):
        return []
    with open(DLQ_FILE, "r") as f:
        return json.load(f)

def save_dlq(dlq):
    with open(DLQ_FILE, "w") as f:
        json.dump(dlq, f, indent=4)
