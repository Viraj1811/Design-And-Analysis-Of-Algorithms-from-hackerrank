#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'viralAdvertising' function below.
#
# The function is expected to return an INTEGER.
# The function accepts INTEGER n as parameter.
#

def viralAdvertising(n):
    # Start with 5 people on Day 1
    shared = 5
    cumulative_likes = 0
    
    # Loop for the given number of days
    for day in range(n):
        # Half of the people like the ad (integer division for floor)
        liked = shared // 2
        
        # Add the daily likes to the cumulative total
        cumulative_likes += liked
        
        # Each person who liked it shares with 3 others for the next day
        shared = liked * 3
        
    return cumulative_likes

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    n = int(input().strip())

    result = viralAdvertising(n)

    fptr.write(str(result) + '\n')

    fptr.close()
