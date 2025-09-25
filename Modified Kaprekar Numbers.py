#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'kaprekarNumbers' function below.
#
# The function accepts following parameters:
#  1. INTEGER p
#  2. INTEGER q
#

def kaprekarNumbers(p, q):
    # A list to store the Kaprekar numbers we find.
    found_numbers = []
    
    # Iterate through every number in the inclusive range from p to q.
    for n in range(p, q + 1):
        # A Kaprekar number must be positive. 1 is a special case that works.
        if n == 1:
            found_numbers.append(n)
            continue
        
        # The number of digits in the original number 'n'.
        d = len(str(n))
        
        # Square the number and convert it to a string.
        square_str = str(n * n)
        
        # The length of the squared number's string must be at least d.
        if len(square_str) >= d:
            # The right part of the split must have 'd' digits.
            right_part_str = square_str[-d:]
            # The left part is whatever is left. It can be empty.
            left_part_str = square_str[:-d]
            
            # Convert the parts back to integers.
            # Handle the case where the left part is empty (its value is 0).
            right_num = int(right_part_str)
            left_num = 0
            if left_part_str:
                left_num = int(left_part_str)
            
            # Check if the sum of the parts equals the original number.
            if left_num + right_num == n:
                found_numbers.append(n)

    # After checking the whole range, print the output.
    if not found_numbers:
        print("INVALID RANGE")
    else:
        # Convert each number in the list to a string and join with spaces.
        print(" ".join(map(str, found_numbers)))

if __name__ == '__main__':
    p = int(input().strip())
    q = int(input().strip())
    kaprekarNumbers(p, q)
