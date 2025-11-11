# main.py
import argparse
from queue.queue_manager import enqueue
from queue.worker import worker_loop
from queue.dlq import list_dlq

def main():
    parser = argparse.ArgumentParser(description="QueueCTL - Job Queue System")
    sub = parser.add_subparsers(dest="command")

    enqueue_cmd = sub.add_parser("enqueue")
    enqueue_cmd.add_argument("job_name")
    enqueue_cmd.add_argument("--arg", nargs="*", help="Job arguments")

    worker_cmd = sub.add_parser("worker")
    worker_cmd.add_argument("start", help="Start worker process")

    dlq_cmd = sub.add_parser("dlq")
    dlq_cmd.add_argument("list", help="View DLQ")

    args = parser.parse_args()

    if args.command == "enqueue":
        enqueue(args.job_name, {"args": args.arg})
    elif args.command == "worker":
        print("👷 Starting worker...")
        worker_loop()
    elif args.command == "dlq":
        list_dlq()

if __name__ == "__main__":
    main()
