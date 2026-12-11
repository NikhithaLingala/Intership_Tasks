# Python Task 07
# Problem: Set .symmetric_difference()
# Platform: HackerRank:https://www.hackerrank.com/challenges/py-set-symmetric-difference-operation/problem
# Concept: Python Sets

n = int(input())
s = set(map(int, input().split()))
m = int(input())
b = set(map(int, input().split()))
print(len(s.symmetric_difference(b)))
