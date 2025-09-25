#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'fairRations' function below.
#
# The function is expected to return a STRING.
# The function accepts INTEGER_ARRAY B as parameter.
#

def fairRations(B):
    # Check for the impossible case first: if the total sum is odd.
    if sum(B) % 2 != 0:
        return "NO"
    
    # Initialize the count of loaves distributed.
    loaves_given = 0
    
    # Iterate through the array up to the second-to-last person.
    # We don't need to check the last person because if all previous people
    # are even, and the total sum is even, the last person must also be even.
    for i in range(len(B) - 1):
        # If the current person has an odd number of loaves...
        if B[i] % 2 != 0:
            # ...give one loaf to them and one to their neighbor.
            B[i] += 1
            B[i+1] += 1
            # This action costs 2 loaves.
            loaves_given += 2
            
    # The result must be returned as a string.
    return str(loaves_given)

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    N = int(input().strip())

    B = list(map(int, input().rstrip().split()))

    result = fairRations(B)

    fptr.write(result + '\n')

    fptr.close()
