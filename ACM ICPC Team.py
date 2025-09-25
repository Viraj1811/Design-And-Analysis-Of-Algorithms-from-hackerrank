#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'acmTeam' function below.
#
# The function is expected to return an INTEGER_ARRAY.
# The function accepts STRING_ARRAY topic as parameter.
#

def acmTeam(topic):
    n = len(topic)
    
    # Initialize variables to store the maximum topics found so far
    # and the number of teams that know that many topics.
    max_topics = 0
    team_count = 0
    
    # Iterate through all unique pairs of attendees.
    # The outer loop goes from the first person to the second-to-last.
    for i in range(n):
        # The inner loop goes from the person after 'i' to the last.
        # This avoids duplicate pairs and pairing a person with themselves.
        for j in range(i + 1, n):
            
            # Combine the knowledge of person 'i' and person 'j'.
            # A team knows a topic if at least one member knows it.
            # This is a perfect use case for a bitwise OR operation.
            # First, convert the binary strings to integers.
            person1_topics = int(topic[i], 2)
            person2_topics = int(topic[j], 2)
            
            combined_topics = person1_topics | person2_topics
            
            # Count the number of topics the team knows by counting the '1's (set bits)
            # in the binary representation of the combined result.
            current_topics = bin(combined_topics).count('1')
            
            # Check if this team sets a new maximum.
            if current_topics > max_topics:
                max_topics = current_topics
                team_count = 1  # Reset the count for this new maximum
            # Check if this team matches the current maximum.
            elif current_topics == max_topics:
                team_count += 1 # Increment the count of teams
                
    return [max_topics, team_count]

if __name__ == '__main__':
    # The 'OUTPUT_PATH' environment variable is used in platforms like HackerRank.
    fptr = open(os.environ.get('OUTPUT_PATH', 'output.txt'), 'w')

    first_multiple_input = input().rstrip().split()

    n = int(first_multiple_input[0])

    m = int(first_multiple_input[1])

    topic = []

    for _ in range(n):
        topic_item = input()
        topic.append(topic_item)

    result = acmTeam(topic)

    fptr.write('\n'.join(map(str, result)))
    fptr.write('\n')

    fptr.close()
