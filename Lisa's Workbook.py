#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'workbook' function below.
#
# The function is expected to return an INTEGER.
# The function accepts following parameters:
#  1. INTEGER n
#  2. INTEGER k
#  3. INTEGER_ARRAY arr
#

def workbook(n, k, arr):
    special_problems_count = 0
    page_number = 1
    
    # Iterate through each chapter's problem count.
    for problems_in_chapter in arr:
        # Iterate through each problem number in the current chapter.
        for problem_number in range(1, problems_in_chapter + 1):
            # A problem is "special" if its number matches the current page number.
            if problem_number == page_number:
                special_problems_count += 1
            
            # A page turn occurs after placing a problem if:
            # 1. The number of problems on the page has reached the max (k).
            # 2. It's the last problem in the chapter (but not also a multiple of k,
            #    as that page turn is already handled).
            if problem_number % k == 0 or problem_number == problems_in_chapter:
                page_number += 1

    # After the last chapter, the page number might increment one extra time
    # if the last problem of the book completes a page. We need to subtract this
    # final, unused page increment.
    return special_problems_count

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    first_multiple_input = input().rstrip().split()

    n = int(first_multiple_input[0])

    k = int(first_multiple_input[1])

    arr = list(map(int, input().rstrip().split()))

    result = workbook(n, k, arr)

    fptr.write(str(result) + '\n')

    fptr.close()
