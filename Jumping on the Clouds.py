#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'jumpingOnClouds' function below.
#
# The function is expected to return an INTEGER.
# The function accepts INTEGER_ARRAY c as parameter.
#

def jumpingOnClouds(c):
    # Initialize the current position and the number of jumps
    current_position = 0
    jumps = 0
    n = len(c)
    
    # We continue jumping as long as we haven't reached the last cloud
    while current_position < n - 1:
        # Greedy choice: always try to jump 2 clouds first.
        # Check if jumping 2 clouds is within the array bounds AND lands on a safe cloud (0).
        if current_position + 2 < n and c[current_position + 2] == 0:
            current_position += 2
        # If a 2-cloud jump isn't possible, a 1-cloud jump must be (as a win is always possible).
        else:
            current_position += 1
        
        # Increment the jump counter for each successful move.
        jumps += 1
        
    return jumps

if __name__ == '__main__':
    # The 'OUTPUT_PATH' environment variable is used in platforms like HackerRank.
    fptr = open(os.environ.get('OUTPUT_PATH', 'output.txt'), 'w')

    n = int(input().strip())

    c = list(map(int, input().rstrip().split()))

    result = jumpingOnClouds(c)

    fptr.write(str(result) + '\n')

    fptr.close()
