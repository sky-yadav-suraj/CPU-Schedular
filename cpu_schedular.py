
# CPU PROCESS SCHEDULING SIMULATOR
# DSA: Circular Queue and Deque


# -------------------------------
# PROCESS CLASS
# -------------------------------

class Process:
    def __init__(self, pid, burst_time, priority=2):
        self.pid = pid
        self.burst_time = burst_time
        self.remaining_time = burst_time
        self.priority = priority
        self.waiting_time = 0
        self.turnaround_time = 0


# -------------------------------
# CIRCULAR QUEUE
# -------------------------------

class CircularQueue:

    def __init__(self, size):
        self.size = size
        self.queue = [None] * size
        self.front = -1
        self.rear = -1

    def is_empty(self):
        return self.front == -1

    def is_full(self):
        return (self.rear + 1) % self.size == self.front

    def enqueue(self, process):

        if self.is_full():
            print("Ready Queue is Full!")
            return False

        if self.is_empty():
            self.front = 0

        self.rear = (self.rear + 1) % self.size
        self.queue[self.rear] = process

        return True

    def dequeue(self):

        if self.is_empty():
            return None

        process = self.queue[self.front]
        self.queue[self.front] = None

        if self.front == self.rear:
            self.front = -1
            self.rear = -1

        else:
            self.front = (self.front + 1) % self.size

        return process

    def display(self):

        if self.is_empty():
            print("Ready Queue is Empty!")
            return

        print("\nReady Queue:")

        i = self.front

        while True:
            p = self.queue[i]
            print(p.pid, end=" -> ")

            if i == self.rear:
                break

            i = (i + 1) % self.size

        print("FRONT")


# -------------------------------
# DEQUE IMPLEMENTATION
# -------------------------------

class Deque:

    def __init__(self, size):
        self.size = size
        self.deque = [None] * size
        self.front = -1
        self.rear = -1

    def is_empty(self):
        return self.front == -1

    def is_full(self):
        return (self.rear + 1) % self.size == self.front

    def insert_front(self, process):

        if self.is_full():
            print("Priority Deque is Full!")
            return False

        if self.is_empty():
            self.front = self.rear = 0

        else:
            self.front = (self.front - 1) % self.size

        self.deque[self.front] = process
        return True

    def insert_rear(self, process):

        if self.is_full():
            print("Priority Deque is Full!")
            return False

        if self.is_empty():
            self.front = self.rear = 0

        else:
            self.rear = (self.rear + 1) % self.size

        self.deque[self.rear] = process
        return True

    def delete_front(self):

        if self.is_empty():
            return None

        process = self.deque[self.front]
        self.deque[self.front] = None

        if self.front == self.rear:
            self.front = self.rear = -1

        else:
            self.front = (self.front + 1) % self.size

        return process

    def display(self):

        if self.is_empty():
            print("Priority Deque is Empty!")
            return

        print("\nPriority Deque:")

        i = self.front

        while True:
            print(self.deque[i].pid, end=" -> ")

            if i == self.rear:
                break

            i = (i + 1) % self.size

        print("END")


# -------------------------------
# CPU SCHEDULER
# -------------------------------

class CPUScheduler:

    def __init__(self):
        self.ready_queue = CircularQueue(20)
        self.priority_deque = Deque(20)
        self.completed = []
        self.process_count = 0
        self.current_time = 0

    def add_process(self):

        pid = input("Enter Process ID: ")

        try:
            burst = int(input("Enter Burst Time: "))

            if burst <= 0:
                print("Burst time must be positive!")
                return

            self.process_count += 1

            process = Process(pid, burst)

            self.ready_queue.enqueue(process)

        except ValueError:
            print("Please enter a valid number!")

    def add_priority_process(self):

        pid = input("Enter Emergency Process ID: ")

        try:
            burst = int(input("Enter Burst Time: "))

            if burst <= 0:
                print("Burst time must be positive!")
                return

            self.process_count += 1

            process = Process(pid, burst, priority=1)

            self.priority_deque.insert_front(process)

        except ValueError:
            print("Please enter a valid number!")

    def execute_emergency(self):

        process = self.priority_deque.delete_front()

        if process is None:
            print("No emergency process available!")
            return

        print("\nExecuting Emergency Process:", process.pid)

        self.current_time += process.remaining_time
        process.remaining_time = 0
        process.turnaround_time = self.current_time

        self.completed.append(process)

        print("Emergency Process Completed!")

    def round_robin(self):

        if self.ready_queue.is_empty():
            print("No normal processes available!")
            return

        try:
            quantum = int(input("Enter Time Quantum: "))

            if quantum <= 0:
                print("Time Quantum must be positive!")
                return

        except ValueError:
            print("Invalid Time Quantum!")
            return

        while not self.ready_queue.is_empty():

            process = self.ready_queue.dequeue()

            execution_time = min(
                quantum, process.remaining_time
            )

            print("\nExecuting:", process.pid)
            print("CPU Time:", execution_time)

            self.current_time += execution_time
            process.remaining_time -= execution_time

            if process.remaining_time > 0:

                self.ready_queue.enqueue(process)

            else:

                process.turnaround_time = self.current_time
                process.waiting_time = (
                    process.turnaround_time - process.burst_time
                )

                self.completed.append(process)

                print(process.pid, "Completed!")

        print("\nAll Normal Processes Completed!")

    def display_completed(self):

        if not self.completed:
            print("No completed processes!")
            return

        print("\nPROCESS EXECUTION REPORT")

        print("-----------------------------------------------")
        print("PID\tBurst\tWaiting\tTurnaround")
        print("-----------------------------------------------")

        for p in self.completed:

            print(
                p.pid, "\t",
                p.burst_time, "\t",
                p.waiting_time, "\t",
                p.turnaround_time
            )

    def menu(self):

        while True:

            print("\n================================")
            print(" CPU PROCESS SCHEDULING SYSTEM")
            print("================================")

            print("1. Add New Process")
            print("2. Display Ready Queue")
            print("3. Execute Round Robin Scheduling")
            print("4. Add Emergency Process")
            print("5. Execute Emergency Process")
            print("6. Display Priority Deque")
            print("7. Display Completed Processes")
            print("8. Exit")

            choice = input("\nEnter Your Choice: ")

            if choice == '1':
                self.add_process()

            elif choice == '2':
                self.ready_queue.display()

            elif choice == '3':
                self.round_robin()

            elif choice == '4':
                self.add_priority_process()

            elif choice == '5':
                self.execute_emergency()

            elif choice == '6':
                self.priority_deque.display()

            elif choice == '7':
                self.display_completed()

            elif choice == '8':
                print("Thank You for Using CPU Scheduler!")
                break

            else:
                print("Invalid Choice! Try Again.")


# -------------------------------
# MAIN PROGRAM
# -------------------------------

scheduler = CPUScheduler()
scheduler.menu()
