# queue/retry.py
import time

def exponential_backoff(base_delay, retry_count):
    delay = base_delay * (2 ** retry_count)
    print(f"⏳ Retrying in {delay:.2f} seconds...")
    time.sleep(delay)
