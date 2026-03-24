import time

# Define process states
READY = "Ready"
RUNNING = "Running"
BLOCKED = "Blocked"
TERMINATED = "Terminated"

class Process:
    def __init__(self, name):
        self.name = name
        self.state = READY

    def change_state(self, new_state):
        print(f"{self.name}: {self.state} → {new_state}")
        self.state = new_state
        time.sleep(1)  # just to slow down output

# Create a process
p1 = Process("P1")

# Simulate transitions
p1.change_state(RUNNING)     # Ready → Running
p1.change_state(BLOCKED)     # Running → Blocked
p1.change_state(READY)       # Blocked → Ready
p1.change_state(RUNNING)     # Ready → Running
p1.change_state(TERMINATED)  # Running → Terminateds