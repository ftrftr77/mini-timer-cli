import time

def start_timer(seconds):
    print(f"Starting timer for {seconds} seconds...")
    time.sleep(seconds)
    print("Time is up!")

start_timer(5)


def reset_timer():
    print("Timer reset!")


print("Mini Timer CLI ready")
