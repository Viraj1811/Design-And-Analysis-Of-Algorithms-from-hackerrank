#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'repeatedString' function below.
#
# The function is expected to return a LONG_INTEGER.
# The function accepts following parameters:
#  1. STRING s
#  2. LONG_INTEGER n
#

def repeatedString(s, n):
    # Count the number of 'a's in the original string s.
    count_a_in_s = s.count('a')
    
    # Calculate how many times the string s fully repeats within n characters.
    num_repetitions = n // len(s)
    
    # Calculate the number of 'a's from these full repetitions.
    total_count = num_repetitions * count_a_in_s
    
    # Calculate the remaining characters after the full repetitions.
    remainder = n % len(s)
    
    # Add the count of 'a's from the remaining substring (the prefix of s).
    total_count += s[:remainder].count('a')
    
    return total_count

if __name__ == '__main__':
    # The 'OUTPUT_PATH' environment variable is used in platforms like HackerRank.
    fptr = open(os.environ.get('OUTPUT_PATH', 'output.txt'), 'w')

    s = input()

    n = int(input().strip())

    result = repeatedString(s, n)

    fptr.write(str(result) + '\n')

    fptr.close()
