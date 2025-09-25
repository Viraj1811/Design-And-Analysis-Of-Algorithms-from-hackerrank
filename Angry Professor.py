#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'angryProfessor' function below.
#
# The function is expected to return a STRING.
# The function accepts following parameters:
#  1. INTEGER k
#  2. INTEGER_ARRAY a
#

def angryProfessor(k, a):
    """
    Determines if the class is cancelled based on student arrival times.

    Args:
        k: The threshold number of students required for class to proceed.
        a: A list of integers representing the arrival times of students.
           Non-positive values (<= 0) mean the student was on time or early.
           Positive values (> 0) mean the student was late.

    Returns:
        "YES" if the class is cancelled (on-time students < k).
        "NO" if the class is not cancelled (on-time students >= k).
    """
    # Count the number of students who arrived on time or early.
    on_time_students = 0
    for arrival_time in a:
        if arrival_time <= 0:
            on_time_students += 1
            
    # A more concise way to count on-time students using a generator expression:
    # on_time_students = sum(1 for time in a if time <= 0)

    # Check if the number of on-time students is less than the threshold.
    if on_time_students < k:
        return "YES"  # Class is cancelled
    else:
        return "NO"   # Class is not cancelled

if __name__ == '__main__':
    # This part of the code handles input and output.
    # It reads the number of test cases, then for each test case,
    # it reads k and the list of arrival times 'a',
    # calls the angryProfessor function, and writes the result.
    
    # It's assumed that this code runs in an environment where
    # os.environ['OUTPUT_PATH'] is defined for writing the output.
    # For local testing, you might want to print the result instead.
    try:
        fptr = open(os.environ['OUTPUT_PATH'], 'w')
    except KeyError:
        # Fallback for local testing if OUTPUT_PATH is not set
        import sys
        fptr = sys.stdout

    t = int(input().strip())

    for t_itr in range(t):
        first_multiple_input = input().rstrip().split()

        n = int(first_multiple_input[0])

        k = int(first_multiple_input[1])

        a = list(map(int, input().rstrip().split()))

        result = angryProfessor(k, a)

        fptr.write(result + '\n')

    if fptr is not sys.stdout:
        fptr.close()
