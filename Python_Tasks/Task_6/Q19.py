# Python Task 06
# Problem: Company Logo
# HackerRank: https://www.hackerrank.com/challenges/most-commons/problem

if __name__ == '__main__':
    s = input()
    from collections import Counter
    count = Counter(s)
    result = sorted(count.items(), key=lambda x: (-x[1], x[0]))
    for char, frequency in result[:3]:
        print(char, frequency)
