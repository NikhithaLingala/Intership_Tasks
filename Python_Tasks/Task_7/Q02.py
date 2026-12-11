
# Python Task 07
# Problem: The Captain's Room
# Platform: HackerRank:https://www.hackerrank.com/challenges/py-the-captains-room/problem
# Concept: Dictionaries and Frequency Counting

k = int(input())
rooms = list(map(int, input().split()))
frequency = {}
# Count the frequency of each room number
for num in rooms:
    if num in frequency:
        frequency[num] += 1
    else:
        frequency[num] = 1
# Find the Captain's room
for num, count in frequency.items():
    if count == 1:
        print(num)
        break
