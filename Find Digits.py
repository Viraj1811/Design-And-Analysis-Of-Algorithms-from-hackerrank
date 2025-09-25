#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'findDigits' function below.
#
# The function is expected to return an INTEGER.
# The function accepts INTEGER n as parameter.
#

def findDigits(n):
    # Initialize a counter for the number of divisors.
    count = 0
    # Use a temporary variable to extract digits without changing the original number.
    temp_n = n
    
    # Loop until all digits of the number have been checked.
    while temp_n > 0:
        # Get the last digit of the number.
        digit = temp_n % 10
        
        # Check two conditions:
        # 1. The digit must not be zero to avoid division by zero errors.
        # 2. The original number 'n' must be perfectly divisible by the digit.
        if digit != 0 and n % digit == 0:
            # If both conditions are met, increment the count.
            count += 1
            
        # Remove the last digit to process the next one.
        temp_n //= 10
        
    # Return the total count of digits that are divisors.
    return count

if __name__ == '__main__':
    # The 'OUTPUT_PATH' environment variable is used in platforms like HackerRank.
    fptr = open(os.environ.get('OUTPUT_PATH', 'output.txt'), 'w')

    t = int(input().strip())

    for t_itr in range(t):
        n = int(input().strip())

        result = findDigits(n)

        fptr.write(str(result) + '\n')

    fptr.close()
