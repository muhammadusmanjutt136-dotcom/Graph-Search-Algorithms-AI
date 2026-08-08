AI Graph Search Algorithms

This repository contains implementations of different **Graph Search Algorithms** used in Artificial Intelligence. The project demonstrates how various search strategies explore a state-space graph to find a path from an initial state to a goal state.

The algorithms are implemented for educational purposes to understand their working, advantages, limitations, completeness, optimality, and computational complexity.

---

 Project Overview

Graph search is one of the fundamental concepts in Artificial Intelligence. It is used to find a path or solution between an **initial state** and a **goal state** by exploring possible states of a problem.

Different search algorithms use different strategies to decide which node should be explored next.

This repository includes both:

* **Uninformed (Blind) Search Algorithms**
* **Informed (Heuristic) Search Algorithms**

---

## 🔎 Algorithms Included

### 1. Breadth-First Search (BFS)

BFS explores nodes level by level. It first explores all nodes at the current depth before moving to the next depth.

**Characteristics:**

* Complete: Yes
* Optimal: Yes, when all step costs are equal
* Uses a Queue (FIFO)
* Suitable for finding the shortest path in an unweighted graph

**Time Complexity:** `O(b^d)`

**Space Complexity:** `O(b^d)`

Where:

* `b` = branching factor
* `d` = depth of the shallowest solution

---

### 2. Depth-First Search (DFS)

DFS explores one branch as deeply as possible before backtracking and exploring another branch.

**Characteristics:**

* Complete: No, for infinite-depth spaces
* Optimal: No
* Uses a Stack (LIFO) or recursion
* Requires less memory than BFS

**Time Complexity:** `O(b^m)`

**Space Complexity:** `O(bm)`

Where `m` is the maximum depth of the search tree.

---

### 3. Uniform Cost Search (UCS)

Uniform Cost Search expands the node with the **lowest path cost**.

It is useful when actions have different costs.

**Characteristics:**

* Complete: Yes, under standard positive-cost assumptions
* Optimal: Yes
* Uses a Priority Queue
* Expands the least-cost path first

**Time Complexity:** Depends on path costs; commonly expressed as `O(b^(1 + ⌊C*/ε⌋))`

**Space Complexity:** Same order as time complexity

Where:

* `C*` = cost of the optimal solution
* `ε` = minimum positive step cost

---

### 4. Depth-Limited Search (DLS)

Depth-Limited Search is a variation of DFS in which the search is restricted to a predefined depth limit.

This prevents DFS from going infinitely deep.

**Characteristics:**

* Complete: Only if the depth limit is sufficient
* Optimal: No
* Uses limited memory
* Useful when the maximum solution depth is known

**Time Complexity:** `O(b^l)`

**Space Complexity:** `O(bl)`

Where `l` is the depth limit.

---

### 5. Iterative Deepening Search (IDS)

Iterative Deepening Search repeatedly performs Depth-Limited Search with increasing depth limits.

For example:

```text
Depth 0
Depth 1
Depth 2
Depth 3
...
```

It combines some advantages of BFS and DFS.

**Characteristics:**

* Complete: Yes
* Optimal: Yes, when step costs are equal
* Low memory requirement
* Suitable when the solution depth is unknown

**Time Complexity:** `O(b^d)`

**Space Complexity:** `O(bd)`

---

### 6. Bidirectional Search

Bidirectional Search performs two simultaneous searches:

* One search starts from the initial state.
* The other starts from the goal state.

The searches continue until they meet.

**Characteristics:**

* Complete: Yes, under suitable conditions
* Optimal: Yes for BFS-style search with equal step costs
* Can significantly reduce the search space
* Requires the goal state to be reversible or searchable backward

**Time Complexity:** Approximately `O(b^(d/2))`

**Space Complexity:** Approximately `O(b^(d/2))`

---

 Informed Search Algorithms

Informed search algorithms use additional information called a **heuristic** to decide which nodes are more promising.

---

### 7. Greedy Best-First Search

Greedy Best-First Search selects the node that appears closest to the goal according to the heuristic function.

It uses:

```text
f(n) = h(n)
```

Where:

* `h(n)` = estimated cost from node `n` to the goal

**Characteristics:**

* Complete: Not always
* Optimal: No
* Can be faster than uninformed search
* Depends heavily on the quality of the heuristic

---

### 8. A* Search

A* Search combines the actual cost from the starting node with the estimated cost to the goal.

It uses:

```text
f(n) = g(n) + h(n)
```

Where:

* `g(n)` = actual cost from start to node `n`
* `h(n)` = estimated cost from `n` to the goal
* `f(n)` = estimated total cost of the solution through `n`

A* is one of the most widely used pathfinding algorithms.

**Characteristics:**

* Complete: Yes, under standard conditions
* Optimal: Yes, when the heuristic is admissible/consistent as required
* Uses a priority queue
* Performance depends heavily on the heuristic

---

### 9. Recursive Best-First Search (RBFS)

Recursive Best-First Search is a memory-efficient informed search algorithm.

It attempts to achieve some of the benefits of A* while using much less memory.

RBFS keeps track of the best alternative path and backtracks when the current path becomes less promising.

**Characteristics:**

* Complete: Under standard conditions
* Optimal: With an admissible heuristic under standard assumptions
* Uses limited memory
* Can regenerate nodes during backtracking

---

### 10. Hill Climbing

Hill Climbing is a local search algorithm. Instead of maintaining a large search tree, it continuously moves toward a neighboring state that appears better.

The algorithm can get stuck in:

* Local maxima
* Plateaus
* Ridges

**Characteristics:**

* Uses very little memory
* Fast for some optimization problems
* Not complete
* Not guaranteed to find the global optimum

---

### 11. Simulated Annealing

Simulated Annealing improves upon basic Hill Climbing by sometimes accepting a worse state.

The probability of accepting a worse state decreases as the **temperature** decreases.

This allows the algorithm to escape local maxima and explore the search space more effectively.

**Characteristics:**

* Uses very little memory
* Can escape local optima
* Not guaranteed to find the optimal solution in practical finite time
* Useful for optimization problems

---

##  Algorithm Comparison

| Algorithm           | Type         | Complete         | Optimal | Main Data Structure |
| ------------------- | ------------ | ---------------- | ------- | ------------------- |
| BFS                 | Uninformed   | Yes              | Yes*    | Queue               |
| DFS                 | Uninformed   | No**             | No      | Stack               |
| UCS                 | Uninformed   | Yes              | Yes     | Priority Queue      |
| DLS                 | Uninformed   | Depends on limit | No      | Stack               |
| IDS                 | Uninformed   | Yes              | Yes*    | Stack               |
| Bidirectional       | Uninformed   | Yes*             | Yes*    | Queue/other         |
| Greedy Best-First   | Informed     | No               | No      | Priority Queue      |
| A*                  | Informed     | Yes*             | Yes*    | Priority Queue      |
| RBFS                | Informed     | Yes*             | Yes*    | Recursion           |
| Hill Climbing       | Local Search | No               | No      | Current State       |
| Simulated Annealing | Local Search | No               | No**    | Current State       |

`*` Depends on assumptions such as equal step costs, finite branching, or heuristic properties.

`**` There are additional conditions under which the behavior can change.

---

##  Project Structure

A typical structure of this repository is:

```text
Graph-Search-Algorithms/
│
├── BFS/
│   └── bfs.py
│
├── DFS/
│   └── dfs.py
│
├── UCS/
│   └── ucs.py
│
├── DLS/
│   └── dls.py
│
├── IDS/
│   └── ids.py
│
├── Bidirectional/
│   └── bidirectional.py
│
├── Greedy-BFS/
│   └── greedy_bfs.py
│
├── A-Star/
│   └── a_star.py
│
├── RBFS/
│   └── rbfs.py
│
├── Hill-Climbing/
│   └── hill_climbing.py
│
├── Simulated-Annealing/
│   └── simulated_annealing.py
│
└── README.md
```

> Adjust the folder and file names according to the actual structure of your repository.

---

## ⚙️ Requirements

* Python 3.x
* Basic knowledge of Artificial Intelligence
* Understanding of graphs and trees

No external libraries are required for the basic implementations unless specified inside individual algorithm files.

---

## How to Run

Clone the repository:

```bash
git clone <YOUR-REPOSITORY-URL>
```

Move into the project directory:

```bash
cd Graph-Search-Algorithms
```

Run an individual algorithm:

```bash
python BFS/bfs.py
```

For example:

```bash
python A-Star/a_star.py
```

The exact command may vary depending on your file and folder names.

---

##  Learning Objectives

This project helps in understanding:

* State-space representation
* Graph and tree traversal
* Uninformed search
* Informed search
* Heuristic functions
* Path finding
* Search complexity
* Completeness and optimality
* Local search and optimization
* Differences between search strategies

---

## 💡 Applications

Graph search algorithms are widely used in:

* 🗺️ GPS and route planning
* 🎮 Game AI and pathfinding
* 🤖 Robotics
* 🧩 Puzzle solving
* 🚗 Autonomous navigation
* 🌐 Network routing
* 📅 Planning and scheduling
* 🧠 Artificial Intelligence problem solving

---

## 🧪 Example Problem

Consider the following graph:

```text
          A
        /   \
       B     C
      / \     \
     D   E     F
              /
             G
```

If `A` is the starting node and `G` is the goal:

* **BFS** explores level by level.
* **DFS** follows one branch deeply before backtracking.
* **UCS** chooses the path with the lowest cost.
* **Greedy Best-First Search** uses the heuristic to move toward the goal.
* **A*** considers both the path cost and heuristic.
* **Hill Climbing** continuously moves toward a better neighboring state.

This demonstrates why different algorithms can produce different search behaviors and results.

---

## 📈 Conclusion

This repository provides practical implementations of major graph search algorithms used in Artificial Intelligence. By implementing and comparing these algorithms, we can understand how different search strategies affect **speed, memory usage, completeness, optimality, and solution quality**.

The project can also be extended by adding visualization, performance measurements, custom graphs, heuristic comparisons, and real-world pathfinding problems.

---

## 👨‍💻 Author

**Muhammad Usman**

BS Computer Science
FAST-NUCES

---

## 📄 License

This project is intended for educational and academic purposes.
