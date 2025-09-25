#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'squares' function below.
#
# The function is expected to return an INTEGER.
# The function accepts following parameters:
#  1. INTEGER a
#  2. INTEGER b
#

def squares(a, b):
    # Find the smallest integer whose square is >= a.
    # This is done by taking the square root of 'a' and finding the ceiling.
    start = math.ceil(math.sqrt(a))
    
    # Find the largest integer whose square is <= b.
    # This is done by taking the square root of 'b' and finding the floor.
    end = math.floor(math.sqrt(b))
    
    # The number of square integers in the range [a, b] is the number of integers
    # in the range [start, end].
    # The count of integers in an inclusive range [x, y] is (y - x + 1).
    # If start > end, it means there are no perfect squares, and the result will be <= 0.
    # We return 0 in that case.
    count = int(end) - int(start) + 1
    
    return max(0, count)

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    # Read the number of test cases.
    q = int(input().strip())

    for q_itr in range(q):
        # Read the range boundaries for each test case.
        first_multiple_input = input().rstrip().split()

        a = int(first_multiple_input[0])

        b = int(first_multiple_input[1])

        # Call the function to get the result.
        result = squares(a, b)

        # Write the result to the output file.
        fptr.write(str(result) + '\n')

    fptr.close()
