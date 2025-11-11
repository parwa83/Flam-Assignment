# queue/queue_manager.py
from .job import Job
from .storage import load_jobs, save_jobs

def enqueue(job_name, args=None):
    job = Job(job_name, args)
    jobs = load_jobs()
    jobs.append(job.to_dict())
    save_jobs(jobs)
    print(f"✅ Job Enqueued: {job.name} (ID: {job.id})")

def get_next_job():
    jobs = load_jobs()
    for job in jobs:
        if job["status"] == "PENDING":
            job["status"] = "IN_PROGRESS"
            save_jobs(jobs)
            return job
    return None

def update_job_status(job_id, status):
    jobs = load_jobs()
    for job in jobs:
        if job["id"] == job_id:
            job["status"] = status
    save_jobs(jobs)
