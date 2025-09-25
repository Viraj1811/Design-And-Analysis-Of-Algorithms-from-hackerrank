#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'taumBday' function below.
#
# The function is expected to return a LONG_INTEGER.
# The function accepts following parameters:
#  1. INTEGER b
#  2. INTEGER w
#  3. INTEGER bc
#  4. INTEGER wc
#  5. INTEGER z
#

def taumBday(b, w, bc, wc, z):
    # Determine the true minimum cost for a single black gift.
    # This is either its original price (bc) or the cost of buying a
    # white gift and converting it (wc + z).
    min_black_cost = min(bc, wc + z)
    
    # Determine the true minimum cost for a single white gift.
    # This is either its original price (wc) or the cost of buying a
    # black gift and converting it (bc + z).
    min_white_cost = min(wc, bc + z)
    
    # The total minimum cost is the number of each gift multiplied
    # by its effective minimum price.
    total_cost = (b * min_black_cost) + (w * min_white_cost)
    
    return total_cost

if __name__ == '__main__':
    # The 'OUTPUT_PATH' environment variable is used in platforms like HackerRank.
    fptr = open(os.environ.get('OUTPUT_PATH', 'output.txt'), 'w')

    t = int(input().strip())

    for t_itr in range(t):
        first_multiple_input = input().rstrip().split()
        b = int(first_multiple_input[0])
        w = int(first_multiple_input[1])
        
        second_multiple_input = input().rstrip().split()
        bc = int(second_multiple_input[0])
        wc = int(second_multiple_input[1])
        z = int(second_multiple_input[2])

        result = taumBday(b, w, bc, wc, z)
        fptr.write(str(result) + '\n')

    fptr.close()
