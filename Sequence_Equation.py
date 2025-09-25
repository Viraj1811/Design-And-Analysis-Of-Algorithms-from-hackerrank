#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'permutationEquation' function below.
#
# The function is expected to return an INTEGER_ARRAY.
# The function accepts INTEGER_ARRAY p as parameter.
#

def permutationEquation(p):
    # Create a list to store the results.
    result = []
    
    # Create a mapping from a value to its 1-based index.
    # This is more efficient than searching with p.index() in a loop.
    # We create a list of size n+1 to use 1-based indexing easily.
    n = len(p)
    position_map = [0] * (n + 1)
    for i in range(n):
        # p[i] is the value, i+1 is its 1-based position
        position_map[p[i]] = i + 1

    # Iterate x from 1 to n
    for x in range(1, n + 1):
        # Step 1: Find the position of x.
        # This is the value of 'z' where p(z) = x.
        z = position_map[x]
        
        # Step 2: Find the position of z.
        # This is the value of 'y' where p(y) = z.
        y = position_map[z]
        
        # Add the final y to the result list.
        result.append(y)
        
    return result

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    n = int(input().strip())

    p = list(map(int, input().rstrip().split()))

    result = permutationEquation(p)

    fptr.write('\n'.join(map(str, result)))
    fptr.write('\n')

    fptr.close()
