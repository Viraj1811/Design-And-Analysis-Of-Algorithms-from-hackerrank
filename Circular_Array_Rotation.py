#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'circularArrayRotation' function below.
#
# The function is expected to return an INTEGER_ARRAY.
# The function accepts following parameters:
#  1. INTEGER_ARRAY a
#  2. INTEGER k
#  3. INTEGER_ARRAY queries
#

def circularArrayRotation(a, k, queries):
    # Get the total number of elements in the array.
    n = len(a)
    
    # Calculate the effective number of rotations.
    # Rotating 'n' times brings the array back to the start.
    effective_k = k % n
    
    # Create a list to hold the results.
    result = []
    
    # For each query index...
    for query_index in queries:
        # ...find the element that will be at this position after rotation.
        # To do this, we find its original index before the rotation.
        # The formula is (query_index - effective_rotations) % n.
        # The modulo handles wrapping around and negative results correctly in Python.
        original_index = (query_index - effective_k) % n
        
        # Append the element from the original array to our result list.
        result.append(a[original_index])
        
    return result

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    first_multiple_input = input().rstrip().split()

    n = int(first_multiple_input[0])

    k = int(first_multiple_input[1])

    q = int(first_multiple_input[2])

    a = list(map(int, input().rstrip().split()))

    queries = []

    for _ in range(q):
        queries_item = int(input().strip())
        queries.append(queries_item)

    result = circularArrayRotation(a, k, queries)

    fptr.write('\n'.join(map(str, result)))
    fptr.write('\n')

    fptr.close()
