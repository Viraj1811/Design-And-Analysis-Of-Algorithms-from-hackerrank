#!/bin/python3

import math
import os
import random
import re
import sys

# Complete the jumpingOnClouds function below.
def jumpingOnClouds(c, k):
    # Initial energy is 100
    energy = 100
    # The number of clouds
    n = len(c)
    # Start at cloud 0
    current_pos = 0
    
    # Loop until we are back at the start.
    # A do-while structure is simulated with `while True` and a break.
    while True:
        # Make a jump of size k, wrapping around the cloud array
        current_pos = (current_pos + k) % n
        
        # Each jump costs 1 energy
        energy -= 1
        
        # If the new cloud is a thunderhead, it costs an extra 2 energy
        if c[current_pos] == 1:
            energy -= 2
            
        # If we've returned to the start, the game is over
        if current_pos == 0:
            break
            
    return energy

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    nk = input().split()

    n = int(nk[0])

    k = int(nk[1])

    c = list(map(int, input().rstrip().split()))

    result = jumpingOnClouds(c, k)

    fptr.write(str(result) + '\n')

    fptr.close()
