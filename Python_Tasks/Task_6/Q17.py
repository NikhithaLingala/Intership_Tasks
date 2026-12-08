# Python Task 06
# Problem: Set .issuperset() Operation
# HackerRank: https://www.hackerrank.com/challenges/py-check-subset/problem

a = set(map(int, input().split()))
n = int(input())
result = True
for i in range(n):
    b = set(map(int, input().split()))
    if not a.issuperset(b) or a == b:
        result = False
        break
print(result)
