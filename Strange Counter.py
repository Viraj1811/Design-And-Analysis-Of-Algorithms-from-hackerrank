#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'strangeCounter' function below.
#
# The function is expected to return a LONG_INTEGER.
# The function accepts LONG_INTEGER t as parameter.
#

def strangeCounter(t):
    # Write your code here
    
    # The initial value and length of the first cycle is 3.
    cycle_length = 3

    # We find which cycle 't' belongs to.
    # If 't' is greater than the length of the current cycle, it means 't'
    # is in a later cycle. We then subtract the current cycle's length
    # from 't' and double the cycle_length to check against the next cycle.
    while t > cycle_length:
        t = t - cycle_length
        cycle_length = cycle_length * 2

    # Once the loop finishes, 'cycle_length' is the starting value of the
    # cycle that 't' is in. The new 't' represents the position
    # within that cycle (e.g., if new t=1, it's the first second of that cycle).
    # The counter value is the starting value minus the elapsed time within the cycle.
    value = cycle_length - t + 1
    
    return value


if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    t = int(input().strip())

    result = strangeCounter(t)

    fptr.write(str(result) + '\n')

    fptr.close()
