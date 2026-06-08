import threading
import time

running = False

def start_scheduler():

    global running

    running = True

    def worker():

        while running:
            print(
                "Blocking simulation running..."
            )
            time.sleep(5)

    threading.Thread(
        target=worker,
        daemon=True
    ).start()


def stop_scheduler():

    global running

    running = False