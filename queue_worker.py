import queue
import threading
from model import generate_response

request_queue = queue.Queue()

def worker():
    while True:
        user_messages, callback = request_queue.get()
        try:
            response = generate_response(user_messages)
            callback(response)
        except Exception as e:
            callback(f"Error: {e}")
        request_queue.task_done()

threading.Thread(target=worker, daemon=True).start()
