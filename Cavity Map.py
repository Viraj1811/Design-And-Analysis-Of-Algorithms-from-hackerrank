#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'cavityMap' function below.
#
# The function is expected to return a STRING_ARRAY.
# The function accepts STRING_ARRAY grid as parameter.
#

def cavityMap(grid):
    n = len(grid)
    # If the grid is 2x2 or smaller, no cavities are possible, so return it as is.
    if n <= 2:
        return grid
        
    # Convert the grid of immutable strings to a mutable list of lists of characters.
    output_grid = [list(row) for row in grid]
    
    # Iterate through the interior cells of the grid (i.e., not the border).
    # Rows run from index 1 to n-2.
    for i in range(1, n - 1):
        # Columns run from index 1 to n-2.
        for j in range(1, n - 1):
            # Get the depth of the current cell.
            current_depth = grid[i][j]
            
            # Get the depths of the four adjacent cells.
            up = grid[i - 1][j]
            down = grid[i + 1][j]
            left = grid[i][j - 1]
            right = grid[i][j + 1]
            
            # Check if the current cell is strictly deeper than all its neighbors.
            # Character comparison works for single digits ('9' > '8' is True).
            if current_depth > up and current_depth > down and \
               current_depth > left and current_depth > right:
                # If it's a cavity, mark it with 'X' in our mutable output grid.
                output_grid[i][j] = 'X'
                
    # Convert the list of lists of characters back to a list of strings and return it.
    return ["".join(row) for row in output_grid]

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    n = int(input().strip())

    grid = []

    for _ in range(n):
        grid_item = input()
        grid.append(grid_item)

    result = cavityMap(grid)

    fptr.write('\n'.join(result))
    fptr.write('\n')

    fptr.close()
