# Python Task 06
# Problem: Set .union() Operation
# HackerRank:https://www.hackerrank.com/challenges/py-set-union/problem

n = int(input())
a = set(map(int, input().split()))
m = int(input())
b = set(map(int, input().split()))
at_least_one = a.union(b)
print(len(at_least_one))
