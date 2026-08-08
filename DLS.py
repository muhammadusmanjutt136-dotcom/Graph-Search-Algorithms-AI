import tkinter as tk

total_rows, total_columns = 9, 9
cell_size = 40

moves = [(-1, 0), (0, 1), (1, 0), (1, 1), (0, -1), (-1, -1)]

hurdles = { (0, 3), (1, 3), (2, 3), (3, 3), (4, 5),(5, 5),
(6, 5),(7, 1), (7, 2), (7, 3), (5, 7), (6, 7)
}


root = tk.Tk()
root.title("Depth-Limited Search (DLS) Grid Animation")
canvas = tk.Canvas(root,width=total_columns * cell_size, height=total_rows * cell_size)
canvas.pack()

def draw_grid(visited_positions, current_position, start_position, goal_position, final_path=None):  
    canvas.delete("all")
    for row in range(total_rows):
        for col in range(total_columns):
            x1 = col * cell_size
            y1 = row * cell_size
            x2 = x1 + cell_size
            y2 = y1 + cell_size
            color = "white"
            if (row, col) in hurdles:
                color = "black"
            elif (row, col) in visited_positions:
                color = "lightblue"
            if final_path and (row, col) in final_path:  
                color = "yellow"
            if (row, col) == current_position:
                color = "orange"
            if (row, col) == start_position:
                color = "green"
            if (row, col) == goal_position:
                color = "red"
            canvas.create_rectangle(x1, y1, x2, y2,fill=color,outline="gray")
    root.update()  



def get_neighbors(Currentrow, Currentcolumn):
    neighbors = []
    for rowChange, colChange in moves:
        nRow = Currentrow + rowChange
        nColumn = Currentcolumn + colChange
        if (0 <= nRow < total_rows and 0 <= nColumn < total_columns and (nRow, nColumn) not in hurdles):
            neighbors.append((nRow, nColumn))
    return neighbors


def dls(start_position, goal_position, depth_limit=20):
    visited_positions = set()
    stack = [(start_position, 0, [start_position])]   
    goal_found = False
    while stack:
        current_position, depth, path = stack.pop()   

        if current_position not in visited_positions:
            visited_positions.add(current_position)


            draw_grid(visited_positions, current_position,start_position, goal_position)
            root.after(100) 


            if current_position == goal_position:
                print("Goal reached at depth ",depth)
                print("Total steps:", len(path) - 1)  
                draw_grid(visited_positions, current_position,start_position, goal_position, final_path=path)  
                goal_found = True
                break

            if depth < depth_limit:
                for neighbor in get_neighbors(current_position[0], current_position[1]):
                    if neighbor not in visited_positions:
                        stack.append((neighbor, depth + 1, path + [neighbor]))
            else:
                print("Depth limit", depth_limit," reached at" ,current_position)
                
    if not goal_found:
        print("Goal not reachable within depth limit due to cutoof.")

start_position = (0, 0)
goal_position = (8, 8)

dls(start_position, goal_position, depth_limit=40)

root.mainloop()
