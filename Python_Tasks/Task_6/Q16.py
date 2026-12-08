# Python Task 06
# Problem: Check Subset
# HackerRank: https://www.hackerrank.com/challenges/py-check-subset/problem

T = int(input())
for i in range(T):
    n = int(input())
    a = set(map(int, input().split()))
    m = int(input())
    b = set(map(int, input().split()))
    print(a.issubset(b))
