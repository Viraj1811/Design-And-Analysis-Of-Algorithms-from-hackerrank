#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'saveThePrisoner' function below.
#
# The function is expected to return an INTEGER.
# The function accepts following parameters:
#  1. INTEGER n
#  2. INTEGER m
#  3. INTEGER s
#

def saveThePrisoner(n, m, s):
    # n: number of prisoners
    # m: number of sweets
    # s: starting chair number

    # The problem is to find the final chair after distributing m sweets
    # in a circle of n chairs, starting from chair s.
    
    # We can calculate this directly without a loop.
    # (s - 1) adjusts the starting position to be 0-indexed.
    # (m - 1) is the number of steps to take after the first sweet is given.
    # % n wraps the result around the circle of n prisoners.
    # + 1 converts the 0-indexed result back to a 1-indexed chair number.
    
    result = ((s - 1) + (m - 1)) % n + 1
    
    return result

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    t = int(input().strip())

    for t_itr in range(t):
        first_multiple_input = input().rstrip().split()

        n = int(first_multiple_input[0])

        m = int(first_multiple_input[1])

        s = int(first_multiple_input[2])

        result = saveThePrisoner(n, m, s)

        fptr.write(str(result) + '\n')

    fptr.close()
