import time

def start_timer(seconds):
    print(f"Starting timer for {seconds} seconds...")
    time.sleep(seconds)
    print("Time is up!")

start_timer(5)
