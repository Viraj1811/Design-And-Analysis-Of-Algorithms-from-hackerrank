#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'formingMagicSquare' function below.
#
# The function is expected to return an INTEGER.
# The function accepts 2D_INTEGER_ARRAY s as parameter.
#

def formingMagicSquare(s):
    # There are only 8 possible 3x3 magic squares. We can pre-define them.
    # All other valid magic squares are just rotations or reflections of these.
    all_magic_squares = [
        [[8, 1, 6], [3, 5, 7], [4, 9, 2]],
        [[6, 1, 8], [7, 5, 3], [2, 9, 4]],
        [[4, 9, 2], [3, 5, 7], [8, 1, 6]],
        [[2, 9, 4], [7, 5, 3], [6, 1, 8]],
        [[8, 3, 4], [1, 5, 9], [6, 7, 2]],
        [[4, 3, 8], [9, 5, 1], [2, 7, 6]],
        [[6, 7, 2], [1, 5, 9], [8, 3, 4]],
        [[2, 7, 6], [9, 5, 1], [4, 3, 8]]
    ]

    # Initialize the minimum cost to a very large value.
    min_cost = float('inf')

    # Iterate through each of the 8 possible magic squares.
    for magic_square in all_magic_squares:
        current_cost = 0
        # Compare the input square 's' with the current magic square element by element.
        for i in range(3):
            for j in range(3):
                # The cost is the absolute difference between the numbers.
                current_cost += abs(s[i][j] - magic_square[i][j])
        
        # Update the minimum cost if the current one is lower.
        min_cost = min(min_cost, current_cost)
            
    return min_cost

if __name__ == '__main__':
    # The 'OUTPUT_PATH' environment variable is used in platforms like HackerRank.
    fptr = open(os.environ.get('OUTPUT_PATH', 'output.txt'), 'w')

    s = []

    for _ in range(3):
        s.append(list(map(int, input().rstrip().split())))

    result = formingMagicSquare(s)

    fptr.write(str(result) + '\n')

    fptr.close()
