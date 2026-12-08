# CPU Process Scheduling Simulator

## 1. Project Overview

The **CPU Process Scheduling Simulator** is a Python-based Data Structures and Algorithms (DSA) project that demonstrates how a CPU manages and executes multiple processes using two important data structures:

- Circular Queue
- Deque (Double-Ended Queue)

The project simulates CPU process scheduling using the **Round Robin Scheduling Algorithm** and manages emergency processes using a Deque.

## 2. Objectives

- Understand the practical implementation of Circular Queue.
- Understand insertion and deletion operations in Deque.
- Simulate CPU scheduling using Round Robin.
- Manage normal and emergency processes.
- Calculate process waiting time and turnaround time.
- Apply DSA concepts to a real-world operating system scenario.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming Language |
| VS Code | Code Editor |
| Circular Queue | Normal Process Scheduling |
| Deque | Emergency Process Management |
| Object-Oriented Programming | Code Organization |

## 4. Data Structures Used

### A. Circular Queue

Circular Queue is used to manage normal processes waiting for CPU execution.

Operations:
- Enqueue: Insert a new process.
- Dequeue: Remove a process from the front.
- Display: Show all processes in the ready queue.

The modulo (`%`) operator is used to move the front and rear positions circularly.

### B. Deque

Deque stands for Double-Ended Queue.

It is used to manage emergency or high-priority processes.

Operations:
- Insert at Front
- Insert at Rear
- Delete from Front
- Display Deque

## 5. Project Features

1. Add New Process
2. Display Ready Queue
3. Execute Round Robin Scheduling
4. Add Emergency Process
5. Execute Emergency Process
6. Display Priority Deque
7. Display Completed Processes
8. Generate Process Execution Report

## 6. Round Robin Scheduling

Round Robin is a CPU scheduling algorithm in which every process receives a fixed amount of CPU time called a **Time Quantum**.

If a process is not completed within its allocated time, it is placed at the rear of the ready queue.

This continues until all normal processes are completed.

## 7. Project Structure

```text
CPU-Process-Scheduling-Simulator/
│
├── cpu_scheduler.py
│
└── README.md
```

## 8. How to Run the Project

**Step 1:** Install Python on your computer.

**Step 2:** Clone the repository.

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

**Step 3:** Open the project folder.

```bash
cd CPU-Process-Scheduling-Simulator
```

**Step 4:** Run the Python file.

```bash
python cpu_scheduler.py
```

## 9. Sample Input

```text
Process P1 - Burst Time: 5
Process P2 - Burst Time: 3
Process P3 - Burst Time: 4

Time Quantum: 2
```

## 10. Sample Execution Order

```text
P1 → P2 → P3 → P1 → P2 → P3 → P1
```

## 11. Performance Analysis

| Operation | Time Complexity |
|---|---|
| Circular Queue Enqueue | O(1) |
| Circular Queue Dequeue | O(1) |
| Deque Insert Front | O(1) |
| Deque Insert Rear | O(1) |
| Deque Delete Front | O(1) |
| Display Queue | O(n) |

## 12. Learning Outcomes

Through this project, we learned:

- Implementation of Circular Queue using arrays.
- Implementation of Deque using arrays.
- Application of Round Robin CPU Scheduling.
- Use of Object-Oriented Programming in Python.
- Understanding of process execution and CPU management.
- Practical application of DSA concepts.

## 13. Future Improvements

- Implement automatic priority-based scheduling.
- Add process arrival time.
- Implement preemptive priority scheduling.
- Add a graphical user interface (GUI).
- Display a Gantt chart for CPU execution.
- Calculate average waiting time and turnaround time.

## 14. Conclusion

The CPU Process Scheduling Simulator demonstrates the practical application of Circular Queue and Deque in CPU process management.

It helps understand how processes are organized, scheduled, and executed using fundamental Data Structures and Algorithms.

---

**Project Type:** Data Structures and Algorithms (DSA)  
**Language:** Python  
**Topic:** Circular Queue and Deque