import socket
import threading
import queue

HOST = '127.0.0.1'
PORT = 5000

job_queue = queue.Queue()

def handle_client(conn, addr):
    try:
        data = conn.recv(1024).decode()

        if data.startswith("JOB"):
            job = data[4:]
            job_queue.put(job)
            print(f"[JOB RECEIVED] {job}")
            conn.send("Job added to queue".encode())

        elif data == "GET_JOB":
            if not job_queue.empty():
                job = job_queue.get()
                conn.send(job.encode())
                print(f"[JOB SENT] {job}")
            else:
                conn.send("NO_JOB".encode())

        elif data.startswith("RESULT"):
            result = data[7:]
            print(f"[JOB RESULT] {result}")
            conn.send("ACK".encode())

    except Exception as e:
        print(e)

    conn.close()


def start_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((HOST, PORT))
    server.listen()

    print("Server started...")

    while True:
        conn, addr = server.accept()
        thread = threading.Thread(target=handle_client, args=(conn, addr))
        thread.start()


start_server()