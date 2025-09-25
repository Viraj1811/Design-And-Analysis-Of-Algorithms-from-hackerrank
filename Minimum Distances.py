#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'minimumDistances' function below.
#
# The function is expected to return an INTEGER.
# The function accepts INTEGER_ARRAY a as parameter.
#

def minimumDistances(a):
    # A dictionary to store the last seen index of each number.
    # Format: {number: index}
    index_map = {}
    
    # Initialize min_distance to a value larger than any possible distance.
    # float('inf') is a convenient way to represent infinity.
    min_distance = float('inf')
    
    # Iterate through the array with both index (i) and value (num).
    for i, num in enumerate(a):
        # Check if we have seen this number before.
        if num in index_map:
            # If so, calculate the distance from the current index
            # to the last seen index of this number.
            distance = i - index_map[num]
            
            # If this new distance is smaller than our current minimum, update it.
            min_distance = min(min_distance, distance)
        
        # Always update the map with the latest index for the current number.
        index_map[num] = i
        
    # After checking all elements, if min_distance was never updated,
    # it means no matching pairs were found. In that case, return -1.
    # Otherwise, return the minimum distance found.
    if min_distance == float('inf'):
        return -1
    else:
        return min_distance

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    n = int(input().strip())

    a = list(map(int, input().rstrip().split()))

    result = minimumDistances(a)

    fptr.write(str(result) + '\n')

    fptr.close()
