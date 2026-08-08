import tkinter as tk
from collections import deque
import time

total_rows, total_columns = 9, 9
cell_size = 40

moves = [(-1, 0), (0, 1), (1, 0), (1, 1), (0, -1), (-1, -1)]

hurdles = { (0, 3), (1, 3), (2, 3), (3, 3), (4, 5),(5, 5),
(6, 5),(7, 1), (7, 2), (7, 3), (5, 7), (6, 7)
}



root = tk.Tk()
root.title("Bidirectional BFS with Meeting Point")
canvas = tk.Canvas(root, width=total_columns * cell_size, height=total_rows * cell_size)
canvas.pack()
def draw_grid(front_start, front_goal, current_start, current_goal, start_position, goal_position, meeting_points):
    canvas.delete("all")
    for row in range(total_rows):
        for col in range(total_columns):
            x1 = col * cell_size
            y1 = row * cell_size
            x2 = x1 + cell_size
            y2 = y1 + cell_size

            pos = (row, col)
            color = "white"

            if pos in hurdles:
                color = "black"
            elif pos in meeting_points:
                color = "purple"  
            elif pos in front_start:
                color = "lightblue"
            elif pos in front_goal:
                color = "lightgreen"

            if pos == current_start or pos == current_goal:
                color = "orange"
            if pos == start_position:
                color = "green"
            if pos == goal_position:
                color = "red"

            canvas.create_rectangle(x1, y1, x2, y2,fill=color,outline="gray")
    root.update()




def getNeighbor(Currentrow, Currentcolumn):
    neighbors = []
    for rowChange, colChange in moves:
        nRow = Currentrow + rowChange
        nColumn = Currentcolumn + colChange
        if (0 <= nRow < total_rows and 0 <= nColumn < total_columns and (nRow, nColumn) not in hurdles):
            neighbors.append((nRow, nColumn))
    return neighbors


def Bidirectional(start_position, goal_position):
    visited_start = set([start_position])
    visited_goal = set([goal_position])
    queue_start = deque([start_position])
    queue_goal = deque([goal_position])


    meeting_points = set()

    while queue_start and queue_goal:
        current_start = queue_start.popleft()
        for neighbor in getNeighbor(*current_start):
            if neighbor not in visited_start:
                visited_start.add(neighbor)
                queue_start.append(neighbor)

        current_goal = queue_goal.popleft()
        for neighbor in getNeighbor(*current_goal):
            if neighbor not in visited_goal:
                visited_goal.add(neighbor)
                queue_goal.append(neighbor)

        meeting_points = visited_start & visited_goal

        draw_grid(visited_start, visited_goal, current_start, current_goal, start_position, goal_position, meeting_points)
        time.sleep(0.1)

        if meeting_points:
            print("Goal reached met at:",meeting_points)
            break
    else:
        print("Goal not reachable.")

start_position = (0, 0)
goal_position = (8, 8)

Bidirectional(start_position, goal_position)
root.mainloop()