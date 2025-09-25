#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'gridSearch' function below.
#
# The function is expected to return a STRING.
# The function accepts following parameters:
#  1. STRING_ARRAY G
#  2. STRING_ARRAY P
#

def gridSearch(G, P):
    # Get the dimensions of the grid and the pattern
    R = len(G)
    r = len(P)
    c = len(P[0])

    # Iterate through each possible top-left corner of a subgrid in G
    # that could potentially match the pattern P.
    for i in range(R - r + 1):
        # Find the starting index of the pattern's first row in the current grid row.
        # This is an optimization over checking every single column.
        start_index = -1
        while True:
            try:
                # Find the next occurrence of P[0] in G[i] after the last found position.
                start_index = G[i].index(P[0], start_index + 1)
                
                # Assume a full match until proven otherwise.
                is_full_match = True
                
                # If the first row matches, check the rest of the pattern's rows.
                for k in range(1, r):
                    # Compare the corresponding slice of the grid with the pattern row.
                    if G[i+k][start_index : start_index + c] != P[k]:
                        is_full_match = False
                        break
                
                # If all rows matched, we've found the pattern.
                if is_full_match:
                    return "YES"
            
            except ValueError:
                # .index() raises ValueError if the substring isn't found.
                # This means no more occurrences of P[0] in this grid row,
                # so we break to move to the next row of G.
                break

    # If the loops complete without finding a match, the pattern is not in the grid.
    return "NO"
if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    t = int(input().strip())

    for t_itr in range(t):
        first_multiple_input = input().rstrip().split()

        R = int(first_multiple_input[0])

        C = int(first_multiple_input[1])

        G = []

        for _ in range(R):
            G_item = input()
            G.append(G_item)

        second_multiple_input = input().rstrip().split()

        r = int(second_multiple_input[0])

        c = int(second_multiple_input[1])

        P = []

        for _ in range(r):
            P_item = input()
            P.append(P_item)

        result = gridSearch(G, P)

        fptr.write(result + '\n')

    fptr.close()
