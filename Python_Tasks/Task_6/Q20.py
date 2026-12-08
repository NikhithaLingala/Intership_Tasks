# Python Task 06
# Problem: Validating Phone Numbers
# HackerRank: https://www.hackerrank.com/challenges/validating-the-phone-number/problem

import re
n = int(input())
for i in range(n):
    number = input()
    if re.match(r'^[789][0-9]{9}$', number):
        print("YES")
    else:
        print("NO")
