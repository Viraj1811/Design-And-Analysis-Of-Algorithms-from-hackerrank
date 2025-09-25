#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'appendAndDelete' function below.
#
# The function is expected to return a STRING.
# The function accepts following parameters:
#  1. STRING s
#  2. STRING t
#  3. INTEGER k
#

def appendAndDelete(s, t, k):
    # Find the length of the common prefix between s and t.
    common_length = 0
    for i in range(min(len(s), len(t))):
        if s[i] == t[i]:
            common_length += 1
        else:
            break

    # Case 1: If the total number of operations required is less than k
    # and the remaining operations can be used up by deleting from an empty string.
    # The remaining operations (k - (len(s) - common_length) - (len(t) - common_length))
    # must be an even number, as each pair of delete/append on an empty string costs 2 moves.
    if (len(s) + len(t) - 2 * common_length) > k:
        return "No"
    elif (len(s) + len(t) - 2 * common_length) % 2 == k % 2:
        return "Yes"
    # Case 2: If we need to delete all characters from s and append all from t.
    # This is possible if k is greater than or equal to the sum of their lengths.
    elif (len(s) + len(t)) <= k:
        return "Yes"
    else:
        return "No"

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    s = input()

    t = input()

    k = int(input().strip())

    result = appendAndDelete(s, t, k)

    fptr.write(result + '\n')

    fptr.close()
