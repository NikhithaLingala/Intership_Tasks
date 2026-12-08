# Python Task 06
# Problem: Set .difference() Operation
# HackerRank: https://www.hackerrank.com/challenges/py-set-difference-operation/problem

n = int(input())
a = set(map(int, input().split()))

m = int(input())
b = set(map(int, input().split()))

only_english = a.difference(b)

print(len(only_english))
