#!/bin/python3

import math
import os
import random
import re
import sys

from collections import Counter

def happyLadybugs(b):
    # Write your code here
    
    # First, count the occurrences of each ladybug color and empty spaces.
    counts = Counter(b)

    # If there is any color of ladybug that appears only once, it's impossible
    # for that ladybug to be happy, so we can immediately say NO.
    for key, val in counts.items():
        if key != '_' and val == 1:
            return "NO"

    # If there are no empty spaces, the ladybugs cannot be moved.
    # In this case, the board must already be in a "happy" state.
    if '_' not in counts:
        for i in range(len(b) - 1):
            # Check if adjacent ladybugs have the same color.
            # A single unhappy pair means we return NO.
            if b[i] != b[i+1] and b[i] != b[i-1 if i > 0 else 0]:
                 # A more direct check for unhappiness
                 is_happy = (i > 0 and b[i] == b[i-1]) or (i < len(b) - 1 and b[i] == b[i+1])
                 if not is_happy:
                     return "NO"

    # If we reach this point, it means one of two things:
    # 1. There is at least one empty space, and we already know there are no
    #    "lonely" single-color ladybugs. This means we can always rearrange
    #    them to be happy.
    # 2. There are no empty spaces, but the loop above confirmed that all
    #    ladybugs are already happy.
    # In both scenarios, the answer is YES.
    return "YES"

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    g = int(input().strip())

    for g_itr in range(g):
        n = int(input().strip())

        b = input()

        result = happyLadybugs(b)

        fptr.write(result + '\n')

    fptr.close()
