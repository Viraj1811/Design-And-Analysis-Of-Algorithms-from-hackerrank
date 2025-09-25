#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'beautifulDays' function below.
#
# The function is expected to return an INTEGER.
# The function accepts following parameters:
#  1. INTEGER i
#  2. INTEGER j
#  3. INTEGER k
#

def beautifulDays(i, j, k):
    # Initialize a counter for beautiful days
    beautiful_day_count = 0
    
    # Loop through each day from i to j (inclusive)
    for day in range(i, j + 1):
        # Reverse the current day's number
        reversed_day = int(str(day)[::-1])
        
        # Check if the absolute difference is evenly divisible by k
        if abs(day - reversed_day) % k == 0:
            # If it is, increment the counter
            beautiful_day_count += 1
            
    # Return the total count of beautiful days
    return beautiful_day_count

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    first_multiple_input = input().rstrip().split()

    i = int(first_multiple_input[0])

    j = int(first_multiple_input[1])

    k = int(first_multiple_input[2])

    result = beautifulDays(i, j, k)

    fptr.write(str(result) + '\n')

    fptr.close()
