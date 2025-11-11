# QueueCTL

A CLI-based background job queue system built in Python.

## Features
- Enqueue jobs
- Run multiple workers
- Retry with exponential backoff
- Dead Letter Queue for failed jobs
- Persistent JSON-based storage
- Full CLI control

## Usage

```bash
# Add job
python main.py enqueue send_email --arg user@example.com

# Start worker
python main.py worker start

# Check DLQ
python main.py dlq list
