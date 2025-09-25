#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'cutTheSticks' function below.
#
# The function is expected to return an INTEGER_ARRAY.
# The function accepts INTEGER_ARRAY arr as parameter.
#

def cutTheSticks(arr):
    # This list will store the number of sticks before each cut.
    result = []
    
    # The loop continues as long as there are sticks in the array.
    # A non-empty list evaluates to True in Python.
    while arr:
        # Record the current number of sticks.
        result.append(len(arr))
        
        # Find the length of the shortest stick(s).
        shortest_stick = min(arr)
        
        # Perform the "cut" operation.
        # Create a new list containing the remaining stick lengths.
        # A stick is kept only if its new length (original - shortest) is greater than 0.
        arr = [stick - shortest_stick for stick in arr if stick - shortest_stick > 0]
        
    return result

if __name__ == '__main__':
    # The 'OUTPUT_PATH' environment variable is used in platforms like HackerRank.
    fptr = open(os.environ.get('OUTPUT_PATH', 'output.txt'), 'w')

    n = int(input().strip())

    arr = list(map(int, input().rstrip().split()))

    result = cutTheSticks(arr)

    fptr.write('\n'.join(map(str, result)))
    fptr.write('\n')

    fptr.close()
