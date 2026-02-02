import time, random

def throttle(min_delay=0.5, max_delay=1.5):
    time.sleep(random.uniform(min_delay, max_delay))
