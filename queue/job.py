# queue/job.py
import uuid
import time

class Job:
    def __init__(self, name, args=None, max_retries=3):
        self.id = str(uuid.uuid4())
        self.name = name
        self.args = args or {}
        self.status = "PENDING"
        self.retries = 0
        self.max_retries = max_retries
        self.created_at = time.time()
    
    def to_dict(self):
        return self.__dict__
