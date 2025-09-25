#!/bin/python3

import math
import os
import random
import re
import sys
from collections import Counter

#
# Complete the 'equalizeArray' function below.
#
# The function is expected to return an INTEGER.
# The function accepts INTEGER_ARRAY arr as parameter.
#

def equalizeArray(arr):
    # The problem constraints state the array will not be empty,
    # but it's good practice to handle this edge case.
    if not arr:
        return 0
    
    # 1. Use collections.Counter to get the frequency of each element.
    #    For an input like [3, 3, 2, 1, 3], this creates a map: {3: 3, 2: 1, 1: 1}
    freq_counts = Counter(arr)
    
    # 2. Find the highest frequency.
    #    This is the size of the largest group of equal elements we can keep.
    #    For the example, the values are [3, 1, 1], so the max is 3.
    max_frequency = max(freq_counts.values())
    
    # 3. The minimum number of deletions is the total number of elements
    #    minus the number of elements we are keeping.
    return len(arr) - max_frequency

if __name__ == '__main__':
    # The 'OUTPUT_PATH' environment variable is used in platforms like HackerRank.
    fptr = open(os.environ.get('OUTPUT_PATH', 'output.txt'), 'w')

    n = int(input().strip())

    arr = list(map(int, input().rstrip().split()))

    result = equalizeArray(arr)

    fptr.write(str(result) + '\n')

    fptr.close()
