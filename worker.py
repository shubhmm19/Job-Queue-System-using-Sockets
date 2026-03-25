import socket
import time

HOST = '127.0.0.1'
PORT = 5000


def execute_job(job):
    parts = job.split()

    if parts[0] == "reverse":
        return parts[1][::-1]

    if parts[0] == "square":
        return str(int(parts[1]) ** 2)

    return "unknown job"


while True:
    worker = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    worker.connect((HOST, PORT))

    worker.send("GET_JOB".encode())
    job = worker.recv(1024).decode()

    worker.close()

    if job == "NO_JOB":
        print("No jobs... waiting")
        time.sleep(3)
        continue

    print("Executing:", job)

    result = execute_job(job)

    result_conn = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    result_conn.connect((HOST, PORT))

    result_conn.send(f"RESULT {job} -> {result}".encode())
    result_conn.recv(1024)

    result_conn.close()