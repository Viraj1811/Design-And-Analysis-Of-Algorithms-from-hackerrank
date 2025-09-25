#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'timeInWords' function below.
#
# The function is expected to return a STRING.
# The function accepts following parameters:
#  1. INTEGER h
#  2. INTEGER m
#

def timeInWords(h, m):
    # Mapping numbers to their word equivalents.
    # We only need up to 29, as "half" covers 30.
    words = {
        1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 
        6: "six", 7: "seven", 8: "eight", 9: "nine", 10: "ten",
        11: "eleven", 12: "twelve", 13: "thirteen", 14: "fourteen",
        15: "quarter", 16: "sixteen", 17: "seventeen", 18: "eighteen",
        19: "nineteen", 20: "twenty", 21: "twenty one", 22: "twenty two",
        23: "twenty three", 24: "twenty four", 25: "twenty five",
        26: "twenty six", 27: "twenty seven", 28: "twenty eight",
        29: "twenty nine", 30: "half"
    }
    
    # Case 1: Exact hour (e.g., 5:00)
    if m == 0:
        return f"{words[h]} o' clock"
    
    # Case 2: "past" the hour (minutes <= 30)
    elif m <= 30:
        hour_str = words[h]
        # Handle "1 minute past"
        if m == 1:
            return f"one minute past {hour_str}"
        # Handle "quarter past" and "half past"
        elif m == 15 or m == 30:
            return f"{words[m]} past {hour_str}"
        # Handle all other "past" cases
        else:
            return f"{words[m]} minutes past {hour_str}"
            
    # Case 3: "to" the next hour (minutes > 30)
    else:
        # The next hour is h+1 (handle rollover from 12 to 1)
        next_hour_str = words[(h % 12) + 1]
        minutes_to = 60 - m
        
        # Handle "1 minute to"
        if minutes_to == 1:
            return f"one minute to {next_hour_str}"
        # Handle "quarter to"
        elif minutes_to == 15:
             return f"{words[minutes_to]} to {next_hour_str}"
        # Handle all other "to" cases
        else:
            return f"{words[minutes_to]} minutes to {next_hour_str}"

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    h = int(input().strip())

    m = int(input().strip())

    result = timeInWords(h, m)

    fptr.write(result + '\n')

    fptr.close()
