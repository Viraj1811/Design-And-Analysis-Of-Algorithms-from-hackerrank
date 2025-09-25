#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'beautifulTriplets' function below.
#
# The function is expected to return an INTEGER.
# The function accepts following parameters:
#  1. INTEGER d
#  2. INTEGER_ARRAY arr
#

def beautifulTriplets(d, arr):
    # Create a set from the list for fast, O(1) average time complexity lookups.
    num_set = set(arr)
    
    # Initialize a counter for the number of beautiful triplets.
    count = 0
    
    # Iterate through each number in the original array.
    # Each number 'x' is a potential first element of a triplet.
    for x in arr:
        # Check if the next two required elements (x + d) and (x + 2*d)
        # exist in the set.
        if (x + d) in num_set and (x + 2 * d) in num_set:
            # If both are found, we have a beautiful triplet.
            count += 1
            
    return count

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    first_multiple_input = input().rstrip().split()

    n = int(first_multiple_input[0])

    d = int(first_multiple_input[1])

    arr = list(map(int, input().rstrip().split()))

    result = beautifulTriplets(d, arr)

    fptr.write(str(result) + '\n')

    fptr.close()
