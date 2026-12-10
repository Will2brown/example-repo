"""Create a function that takes a grid of # and -, where each #
represents a mine and each dash represents a mine-free spot.

Return a grid where each dash is replaced by a digit, indicating the
number of mines immediately adjacent to the spot, i.e. horizontally,
vertically and diagonally.

e.g. Input
[   ["-", "-", "-", "#", "#"],
    ["-", "#", "-", "-", "-"],
]

e.g. output:
[   [1, 1, 2, "#", "#"],
    [1, "#", "3", 3, 2],
]

"""
"""NB: NW = -1,-1, etc"""

# Define Preset Grid with bombs.
grid = [
    ["-", "-", "#", "-", "-"],
    ["-", "#", "#", "#", "-"],
    ["-", "#", "-", "#", "-"],
    ["-", "#", "#", "#", "-"],
    ["#", "-", "-", "-", "#"]
]
output_grid = []  # Placeholder grid for output.

for row in range(len(grid)):  # Isolates and assigns a value of 0-4 per row.
    new_row = []  # list to catch new rows.

    for col in range(len(grid[row])):  # Isolates and assigns a value of 0-4 per column.

        if grid[row][col] == "#":  # Keeps new grid output bombs in place.
            new_row.append("#")
        else:
            count = 0  # this is the starting number of adjacent bombs.

            for dr in [-1, 0, 1]:  # runs through all adjacent rows
                for dc in [-1, 0, 1]:  # internal to the prior loop, runs through all adjacent columns.
                    r = row + dr  # works out new position.
                    c = col + dc

                    if 0 <= r < len(grid) and 0 <= c < len(grid[0]):
                        if grid[r][c] == "#":  # Checks if bomb, if so, increase count of bombs.
                            count += 1
            
            new_row.append(count)  # adds the number of adjacent bombs to the new_row, or a bomb.
    output_grid.append(new_row)  # adds the new rows to the output grid.

for row in output_grid:
    print(row)