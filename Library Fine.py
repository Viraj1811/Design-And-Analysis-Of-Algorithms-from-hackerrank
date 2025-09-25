#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'libraryFine' function below.
#
# The function is expected to return an INTEGER.
# The function accepts following parameters:
#  1. INTEGER d1 (returned day)
#  2. INTEGER m1 (returned month)
#  3. INTEGER y1 (returned year)
#  4. INTEGER d2 (due day)
#  5. INTEGER m2 (due month)
#  6. INTEGER y2 (due year)
#

def libraryFine(d1, m1, y1, d2, m2, y2):
    # Check for the highest priority fine: returning in a later year.
    if y1 > y2:
        return 10000
    
    # If the years are the same, check the months.
    if y1 == y2:
        # If returned in a later month.
        if m1 > m2:
            return 500 * (m1 - m2)
        
        # If the month is also the same, check the day.
        if m1 == m2:
            # If returned on a later day.
            if d1 > d2:
                return 15 * (d1 - d2)

    # If the book was returned on time or early (y1 < y2, or y1=y2 and m1 < m2, etc.),
    # none of the above conditions will be met, so the fine is 0.
    return 0

if __name__ == '__main__':
    # The 'OUTPUT_PATH' environment variable is used in platforms like HackerRank.
    fptr = open(os.environ.get('OUTPUT_PATH', 'output.txt'), 'w')

    first_multiple_input = input().rstrip().split()
    d1 = int(first_multiple_input[0])
    m1 = int(first_multiple_input[1])
    y1 = int(first_multiple_input[2])

    second_multiple_input = input().rstrip().split()
    d2 = int(second_multiple_input[0])
    m2 = int(second_multiple_input[1])
    y2 = int(second_multiple_input[2])

    result = libraryFine(d1, m1, y1, d2, m2, y2)

    fptr.write(str(result) + '\n')

    fptr.close()
