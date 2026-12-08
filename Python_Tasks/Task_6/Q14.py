# Python Task 06
# Problem: Set .intersection() Operation
# HackerRank: https://www.hackerrank.com/challenges/py-set-intersection-operation/problem

n = int(input())
a = set(map(int, input().split()))

m = int(input())
b = set(map(int, input().split()))

both = a.intersection(b)

print(len(both))
