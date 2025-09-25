#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'chocolateFeast' function below.
#
# The function is expected to return an INTEGER.
# The function accepts following parameters:
#  1. INTEGER n
#  2. INTEGER c
#  3. INTEGER m
#

def chocolateFeast(n, c, m):
    # Step 1: Calculate the initial number of chocolates Bobby can buy.
    chocolates_eaten = n // c
    
    # He starts with a number of wrappers equal to the chocolates he just bought.
    wrappers = chocolates_eaten
    
    # Step 2: Start a loop to handle the wrapper exchange promotion.
    # This continues as long as he has enough wrappers to trade in.
    while wrappers >= m:
        # Calculate how many new chocolates he can get from his wrappers.
        new_chocolates_from_wrappers = wrappers // m
        
        # Add these new chocolates to his total.
        chocolates_eaten += new_chocolates_from_wrappers
        
        # Update his wrapper count for the next iteration.
        # It's the sum of leftover wrappers from the trade plus the
        # new wrappers from the chocolates he just got.
        wrappers = (wrappers % m) + new_chocolates_from_wrappers
        
    return chocolates_eaten

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    t = int(input().strip())

    for t_itr in range(t):
        first_multiple_input = input().rstrip().split()

        n = int(first_multiple_input[0])

        c = int(first_multiple_input[1])

        m = int(first_multiple_input[2])

        result = chocolateFeast(n, c, m)

        fptr.write(str(result) + '\n')

    fptr.close()
