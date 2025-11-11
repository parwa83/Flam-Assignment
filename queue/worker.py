# queue/worker.py
import time
from multiprocessing import Process
from .queue_manager import get_next_job, update_job_status
from .storage import load_dlq, save_dlq
from .retry import exponential_backoff

def execute_job(job):
    print(f"🚀 Executing Job: {job['name']} (ID: {job['id']})")
    try:
        # Example: Simulate task
        if job['name'] == "fail_job":
            raise Exception("Simulated failure")
        time.sleep(2)
        update_job_status(job['id'], "COMPLETED")
        print(f"✅ Job {job['id']} completed successfully!")
    except Exception as e:
        job['retries'] += 1
        print(f"❌ Job {job['id']} failed: {e}")
        if job['retries'] > job['max_retries']:
            dlq = load_dlq()
            dlq.append(job)
            save_dlq(dlq)
            update_job_status(job['id'], "FAILED_DLQ")
            print("💀 Job moved to DLQ")
        else:
            exponential_backoff(2, job['retries'])
            update_job_status(job['id'], "PENDING")

def worker_loop():
    while True:
        job = get_next_job()
        if job:
            execute_job(job)
        else:
            time.sleep(3)
