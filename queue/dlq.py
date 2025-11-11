# queue/dlq.py
from .storage import load_dlq

def list_dlq():
    dlq = load_dlq()
    if not dlq:
        print("🎉 No jobs in DLQ.")
        return
    print("\n🧾 Dead Letter Queue:")
    for job in dlq:
        print(f"ID: {job['id']} | Name: {job['name']} | Retries: {job['retries']}")
